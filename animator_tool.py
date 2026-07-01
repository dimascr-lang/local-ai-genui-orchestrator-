# animator_tool.py
import json
import requests
import time
import os
import random
from colorama import init, Fore, Style

init(autoreset=True)
server_address = "127.0.0.1:8188"

def generate_transit_gif(gif_name, movement_prompt):
    """
    БЕСПЛАТНЫЙ ЛОКАЛЬНЫЙ АНИМАЦИОННЫЙ СБОРЩИК
    Генерирует 16-кадровые GIF-дорожки перемещения силами вашей RTX 5050.
    """
    random_seed = random.randint(0, 1125899906842624)
    
    # 1 в 1 граф вашей Пони XL с интеграцией бесплатного анимационного ядра mm_sdxl
    animated_workflow = {
      "1": {
        "inputs": { "ckpt_name": "fallenleafNSFWXLPony_v07Steps16.safetensors" },
        "class_type": "CheckpointLoaderSimple"
      },
      "50": {
        "inputs": {
          "model_name": "mm_sdxl_v10_beta.ckpt",
          "beta_schedule": "sqrt_linear"
        },
        "class_type": "AnimateDiffLoaderWithContext"
      },
      "4": {
        "inputs": {
          "seed": random_seed,
          "steps": 16, 
          "cfg": 5,
          "sampler_name": "ddpm",
          "scheduler": "karras",
          "denoise": 1,
          "model": ["50", 0], 
          "positive": ["36", 0],
          "negative": ["6", 0],
          "latent_image": ["10", 0]
        },
        "class_type": "KSampler"
      },
      "6": {
        "inputs": {
          "text": "bad quality, text, watermark, character, human, solo, 1girl, worst quality, blurry",
          "clip": ["1", 1]
        },
        "class_type": "CLIPTextEncode"
      },
      "10": {
        "inputs": { 
          "width": 1024, 
          "height": 576, 
          "batch_size": 16 # Жестко забиваем таймлайн на 16 кадров движения
        },
        "class_type": "EmptySD3LatentImage"
      },
      "12": {
        "inputs": { "samples": ["4", 0], "vae": ["1", 2] },
        "class_type": "VAEDecode"
      },
      "36": {
        "inputs": { "text": movement_prompt, "clip": ["1", 1] },
        "class_type": "CLIPTextEncode"
      },
      "80": {
        "inputs": {
          "frame_rate": 8,
          "loop_count": 0,
          "filename_prefix": gif_name,
          "images": ["12", 0]
        },
        "class_type": "AnimateDiffCombine"
      }
    }
    
    try:
        print(Fore.YELLOW + f"\n[ИИ-АНИМАТОР]: Отправляю промпт в ComfyUI...")
        print(Fore.CYAN + f"[ЛОКАЦИЯ ДЛЯ GIF]: {gif_name}.gif")
        
        p = {"prompt": animated_workflow}
        response = requests.post(f"http://{server_address}/prompt", data=json.dumps(p).encode('utf-8'))
        
        if response.status_code == 200:
            print(Fore.MAGENTA + "[ВИДЕОКАРТА]: Кручу KSampler для 16 кадров. Ждём около 15 секунд...")
            time.sleep(15.0)
            
            comfy_output_dir = "C:\\ComfyUI_windows_portable\\ComfyUI\\output"
            game_moves_dir = "C:\\tavern_core\\static\\moves"
            os.makedirs(game_moves_dir, exist_ok=True)
            
            if os.path.exists(comfy_output_dir):
                # Ищем готовую гифку на диске
                files = [os.path.join(comfy_output_dir, f) for f in os.listdir(comfy_output_dir) if f.startswith(gif_name) and f.endswith('.gif')]
                if files:
                    latest_gif = max(files, key=os.path.getmtime)
                    target_path = os.path.join(game_moves_dir, f"{gif_name}.gif")
                    
                    import shutil
                    shutil.copy(latest_gif, target_path)
                    print(Fore.GREEN + Style.BRIGHT + f"[УСПЕХ]: Дорожка перемещения {gif_name}.gif бесплатно уложена в движок!")
                    return True
                else:
                    print(Fore.RED + "[ОШИБКА]: Файл .gif не найден в папке output ComfyUI. Проверьте имя ноды AnimateDiffCombine.")
        else:
            print(Fore.RED + f"[ОШИБКА]: ComfyUI отклонил запрос. Статус: {response.status_code}")
    except Exception as e:
        print(Fore.RED + f"[КРИТИЧЕСКИЙ СБОЙ]: {e}")
    return False

if __name__ == "__main__":
    # Быстрый тест запуска из консоли по умолчанию выпекает дорожку к реке
    test_prompt = "score_9, score_8_up, score_7_up, source_anime, background, no_humans, scenery, first-person view walking forward along a beautiful river bank, water splashing, moving forward, wind blowing grass, highres, smooth animation"
    generate_transit_gif("to_reka", test_prompt)
