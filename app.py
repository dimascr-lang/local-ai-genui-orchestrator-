# app.py (Gold Edition v7.5 - Factory Safe Router)
import time
import os
import requests
from fastapi import FastAPI, Body, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from colorama import init, Fore, Style

import config
import comfy_api
import game_state
import templates
import core_logic

init(autoreset=True)
app = FastAPI(title="Crystal RPG Engine v7.5")

os.makedirs("./static/outputs", exist_ok=True)
os.makedirs("./static/environments", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

game_state.load_history_from_file()

AI_AGENTS = {
    "b2b_assistant": {
        "name": "ИИ-Ассистент", 
        "system_prompt": "Ты ИИ-Ассистент. Отвечай на русском языке. Общайся в ролевом стиле. Описывай свои физические действия, мимику и позы строго в звездочках."
    }
}

@app.get("/", response_class=HTMLResponse)
async def get_game_screen():
    current_id = game_state.current_location_id if game_state.current_location_id in core_logic.WORLD_MAP else "izba"
    loc = core_logic.WORLD_MAP[current_id]
    last_reply = next((m["content"] for m in reversed(game_state.chat_history) if m["role"] == "assistant"), "Привет! Нажми на карту сверху.")
    return templates.render_cinematic_page(
        location_name=loc["name"], chat_text=last_reply,
        current_bg=f"/static/environments/{current_id}.png",
        face_url="/static/outputs/face_avatar.png",
        mini_pose_url="/static/outputs/mini_pose.png"
    )

@app.post("/move")
async def handle_movement(data: dict = Body(...)):
    target_id = data.get("target_id", "")
    current_id = game_state.current_location_id if game_state.current_location_id in core_logic.WORLD_MAP else "izba"
    current_loc = core_logic.WORLD_MAP[current_id]
    
    if target_id in current_loc["allowed_moves"]:
        move_gif_path = current_loc["allowed_moves"][target_id] 
        game_state.current_location_id = target_id
        new_loc = core_logic.WORLD_MAP[target_id]
        
        print(Fore.MAGENTA + Style.BRIGHT + f"[КАРТА]: Переход в -> {new_loc['name']}. Сборка ИИ-декораций...")
        bg_workflow = comfy_api.build_heavy_background_graph(new_loc["system_lore"])
        img_bytes = comfy_api.generate_and_get_bytes(bg_workflow, target_prefix="crystal_bg")
        
        if img_bytes:
            with open(f"./static/environments/{target_id}.png", "wb") as f: f.write(img_bytes)

        game_state.save_history_to_file()
        return {
            "status": "moved", "loc_name": new_loc["name"],
            "bg_image": f"/static/environments/{target_id}.png", "move_gif": move_gif_path 
        }
    return {"status": "denied", "reason": "Дорожки туда нет!"}

@app.post("/send")
async def handle_message(data: dict = Body(...)):
    text = data.get("text", "")
    print(Fore.CYAN + f"\n[ИГРОК]: {text}")
    game_state.chat_history.append({"role": "user", "content": text})

    current_id = game_state.current_location_id if game_state.current_location_id in core_logic.WORLD_MAP else "izba"
    current_loc_data = core_logic.WORLD_MAP[current_id]
    bot_reply = "*задумалась и смотрит на тебя*"
    
    try:
        dynamic_system = f"{AI_AGENTS['b2b_assistant']['system_prompt']}\n\n[ТЕКУЩЕЕ ОКРУЖЕНИЕ]: {current_loc_data['system_lore']}"
        short_history = game_state.chat_history[-4:] if len(game_state.chat_history) > 4 else game_state.chat_history

        ollama_response = requests.post("http://localhost:11434/api/chat", json={
            "model": "gemma4-uncensored:latest", 
            "messages": [{"role": "system", "content": dynamic_system}] + short_history, "stream": False
        }, timeout=25)
        if ollama_response.status_code == 200:
            bot_reply = ollama_response.json().get("message", {}).get("content", bot_reply).strip()
    except Exception as e:
        print(Fore.RED + f"[OLLAMA ERROR]: {e}")

    print(Fore.GREEN + f"[СЕРАФИНА]: {bot_reply}")
    game_state.chat_history.append({"role": "assistant", "content": bot_reply})
    
    product_style = core_logic.get_wildcard("product_styles", bot_reply)
    ui_mood = core_logic.get_wildcard("ui_moods", bot_reply)
    translated_action = core_logic.translate_to_english(bot_reply)
    _, chosen_pose_param, _ = core_logic.get_smart_pose(bot_reply, config.COMFY_INPUT_DIR)
    
    game_state.current_scene_data = {
        "translated_action": translated_action, "chosen_pose_param": chosen_pose_param,
        "product_style": product_style, "ui_moods": ui_mood
    }

    # ИСПРАВЛЕНО: Передаем аргументы строго по новым именам img_width и img_height
    face_workflow = comfy_api.build_advanced_graph(translated_action, None, ui_mood, product_style, img_width=256, img_height=256)
    img_bytes = comfy_api.generate_and_get_bytes(face_workflow, target_prefix="crystal_pony")
    if img_bytes:
        with open("./static/outputs/face_avatar.png", "wb") as f: f.write(img_bytes)

    mini_pose_workflow = comfy_api.build_mini_pose_graph(translated_action)
    mini_bytes = comfy_api.generate_and_get_bytes(mini_pose_workflow, target_prefix="crystal_mini")
    if mini_bytes:
        with open("./static/outputs/mini_pose.png", "wb") as f: f.write(mini_bytes)

    game_state.save_history_to_file()
    return {
        "status": "success", "reply": bot_reply, 
        "face_url": f"/static/outputs/face_avatar.png?v={time.time()}", 
        "mini_pose_url": f"/static/outputs/mini_pose.png?v={time.time()}", 
        "bg_url": f"/static/environments/{current_id}.png"
    }

@app.post("/generate_full_art")
async def generate_full_art():
    sd = game_state.current_scene_data
    full_action = f"{sd['translated_action']}, {sd['chosen_pose_param']}"
    workflow = comfy_api.build_advanced_graph(full_action, None, sd["ui_moods"], sd["product_style"], img_width=832, img_height=1216)
    
    # Корректируем заводские шаги для тяжелого арта
    workflow["4"]["inputs"]["steps"] = 24
    workflow["4"]["inputs"]["cfg"] = 2.0
    workflow["4"]["inputs"]["sampler_name"] = "euler_ancestral"

    img_bytes = comfy_api.generate_and_get_bytes(workflow, target_prefix="crystal_pony")
    if img_bytes:
        with open("./static/outputs/full_body_art.png", "wb") as f: f.write(img_bytes)
        return {"full_art_url": f"/static/outputs/full_body_art.png?v={time.time()}"}
    return {"full_art_url": ""}


