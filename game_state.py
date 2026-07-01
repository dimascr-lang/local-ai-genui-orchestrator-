# game_state.py
import json
import os
from colorama import Fore

chat_history = []
current_location_id = "izba"

current_scene_data = {
    "translated_action": "",
    "chosen_pose_name": "",   # Файл 1: изображение костей
    "chosen_pose_param": "",  # Файл 2: конфиг костей
    "outfit": "",
    "emotions": ""
}

def save_history_to_file():
    try:
        with open("chat_save.json", "w", encoding="utf-8") as f:
            json.dump({"current_location_id": current_location_id, "chat_history": chat_history}, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(Fore.RED + f"[ОШИБКА АВТОСЕЙВА]: {e}")

def load_history_from_file():
    global chat_history, current_location_id
    save_path = "chat_save.json"
    if os.path.exists(save_path):
        try:
            with open(save_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                chat_history = data.get("chat_history", [])
                current_location_id = data.get("current_location_id", "izba")
                print(Fore.GREEN + "[СИСТЕМА ПАМЯТИ] Прогресс успешно восстановлен.")
        except Exception as e:
            chat_history = []
            current_location_id = "izba"

