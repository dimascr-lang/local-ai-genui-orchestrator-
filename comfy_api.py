# comfy_api.py (Gold Edition v7.5 - Tied Prompts & Close-up Face)
import json
import requests
import time
import os
import random

server_address = "127.0.0.1:8188"
client_id = "crystal_player"

def build_advanced_graph(translated_action, chosen_pose_name, ui_mood, product_style, img_width=256, img_height=256):
    """
    ГРАФ АВАТАРА ЛИЦА (Pony XL). 
    ИСПРАВЛЕНО: Добавлен тег extreme close-up для максимального приближения лица персонажа.
    """
    # Добавили (extreme close-up portrait:1.4) для приближения лица
    b2b_assistant_core_dna = (
        "score_9, score_8_up, score_7_up, source_anime, masterpiece, masterwork, highly detailed, "
        "(extreme close-up portrait of 1girl:1.4), (gorgeous b2b_assistant:1.3), (18 years old:1.2), "
        "(extremely cute face:1.2), flawless soft skin, (mesmerizing large blue eyes:1.3), "
        "long light-chestnut hair, beautiful detailed braided hair, elegant strands framing face, "
        "wearing traditional clothing, cinematic soft lighting, sharp focus"
    )
    
    full_positive_text = f"{b2b_assistant_core_dna}, {translated_action}, {ui_mood}, {product_style}"
    random_seed = random.randint(0, 1125899906842624)
    prefix = "crystal_pony"

    return {
      "1": { "inputs": { "ckpt_name": "fallenleafNSFWXLPony_v07Steps16.safetensors" }, "class_type": "CheckpointLoaderSimple" },
      "4": {
        "inputs": {
          "seed": random_seed, "steps": 24, "cfg": 2.0, "sampler_name": "euler_ancestral", "scheduler": "normal", "denoise": 1.0,
          "model": ["1", 0], "positive": ["36", 0], "negative": ["6", 0], "latent_image": ["10", 0]
        }, "class_type": "KSampler"
      },
      "6": { "inputs": { "text": "worst quality, low quality, deformed, distorted, bad anatomy, look like real human, photo, 3d render, split screen, multiple views, bad eyes", "clip": ["1", 1] }, "class_type": "CLIPTextEncode" },
      "8": { "inputs": { "filename_prefix": prefix, "images": ["12", 0] }, "class_type": "SaveImage" },
      "10": { "inputs": { "width": img_width, "height": img_height, "batch_size": 1 }, "class_type": "EmptyLatentImage" },
      "12": { "inputs": { "samples": ["4", 0], "vae": ["1", 2] }, "class_type": "VAEDecode" },
      "36": { "inputs": { "text": full_positive_text, "clip": ["1", 1] }, "class_type": "CLIPTextEncode" }
    }

def build_mini_pose_graph(translated_action, ui_mood="", product_style=""):
    """
    ГРАФ МИНИ-ПОЗЫ (SD 1.5). 
    ИСПРАВЛЕНО: Теперь сюда принудительно пробрасываются те же эмоции и одежда, связывая её с лицом!
    """
    random_seed = random.randint(0, 1125899906842624)
    
    # Связываем по смыслу: подставляем текущую одежду и эмоции в промпт позы
    positive_text = f"masterpiece, anime style, 1girl, gorgeous b2b_assistant, full body shot, wide angle view, full length portrait, standing stance, visible legs, {translated_action}, {ui_mood}, {product_style}"
    prefix = "crystal_mini"

    return {
      "101": { "inputs": { "ckpt_name": "ultraRealisticByStable_v25.safetensors" }, "class_type": "CheckpointLoaderSimple" },
      "104": {
        "inputs": { "seed": random_seed, "steps": 8, "cfg": 2.5, "sampler_name": "lcm", "scheduler": "normal", "denoise": 1.0, "model": ["101", 0], "positive": ["136", 0], "negative": ["106", 0], "latent_image": ["110", 0] },
        "class_type": "KSampler"
      },
      "106": { "inputs": { "text": "bad anatomy, low quality, worst quality, photo, real human, close up, face shot", "clip": ["101", 1] }, "class_type": "CLIPTextEncode" },
      "108": { "inputs": { "filename_prefix": prefix, "images": ["112", 0] }, "class_type": "SaveImage" },
      "110": { "inputs": { "width": 256, "height": 384, "batch_size": 1 }, "class_type": "EmptyLatentImage" },
      "112": { "inputs": { "samples": ["104", 0], "vae": ["101", 2] }, "class_type": "VAEDecode" },
      "136": { "inputs": { "text": positive_text, "clip": ["101", 1] }, "class_type": "CLIPTextEncode" }
    }

def build_heavy_background_graph(location_lore):
    """Фоновый конвейер широких декораций ТВ"""
    clean_bg_prompt = f"masterpiece, masterwork, highly detailed, scenery, landscape, beautiful background, {location_lore}"
    workflow = build_advanced_graph(clean_bg_prompt, None, "scenery, background, no_humans, wallpaper, widescreen", "", img_width=832, img_height=512)
    workflow["36"]["inputs"]["text"] = f"score_9, score_8_up, score_7_up, source_anime, masterpiece, masterwork, highly detailed, scenery, landscape, beautiful environment, {location_lore}"
    workflow["4"]["inputs"]["steps"] = 24
    workflow["4"]["inputs"]["cfg"] = 2.0
    workflow["4"]["inputs"]["sampler_name"] = "euler_ancestral"
    workflow["8"]["inputs"]["filename_prefix"] = "crystal_bg"
    return workflow

def generate_and_get_bytes(workflow_graph, target_prefix=""):
    try:
        p = {"prompt": workflow_graph, "client_id": client_id}
        response = requests.post(f"http://{server_address}/prompt", data=json.dumps(p).encode('utf-8'))
        if response.status_code == 200:
            time.sleep(3.5)
            comfy_output_dir = "C:\\ComfyUI_windows_portable\\ComfyUI\\output"
            if os.path.exists(comfy_output_dir):
                all_files = [os.path.join(comfy_output_dir, f) for f in os.listdir(comfy_output_dir) if f.lower().endswith('.png') and target_prefix.lower() in f.lower()]
                if all_files:
                    latest_file = max(all_files, key=os.path.getmtime)
                    with open(latest_file, "rb") as image_file: return image_file.read()
    except Exception as e: print(f"intercept error: {e}")
    return None
