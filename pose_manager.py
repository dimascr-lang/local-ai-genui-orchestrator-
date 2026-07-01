# pose_manager.py
import os
import glob
import random
from colorama import Fore, Style

def get_smart_pose(russian_text, comfy_input_dir):
    """
    Управляет гигантской базой из 800+ поз ControlNet.
    ЖЕСТКИЙ ПРИОРИТЕТ ГЕОМЕТРИИ: Автоматически возвращает имя файла, 
    правильные теги ракурса для Pony XL и силу давления для ноды 39.
    """
    text = russian_text.lower()
    category = "random"
    
    # 1. АБСОЛЮТНЫЙ ПРИОРИТЕТ: ИНТИМНЫЙ РАЗВОР ОТ ТЕЛА И РАСКРЫТИЕ НОГ
    if any(w in text for w in ["попу", "анус", "ягодиц", "раздвину", "задом", "спиной", "прогиб", "ноги", "бедер"]):
        category = "backside"
        print(Fore.RED + Style.BRIGHT + "[POSE] ЖЕСТКИЙ ТРИГГЕР: Силой требую ракурс со спины/раскрытия ног!")
    
    # 2. Бытовые фильтры (сработают только если нет интимных маркеров)
    else:
        if any(w in text for w in ["сидит", "сел", "стул", "пенек", "кресло"]):
            category = "sitting"
        elif any(w in text for w in ["лежит", "спит", "кровать", "пол", "сено", "диван"]):
            category = "laying"

    print(Fore.BLUE + f"[POSE] Манифест 4.0 определил геометрическую категорию: [{category}]")
    
    # Текстовые теги и сила для нод ComfyUI в зависимости от категории
    if category == "backside":
        pose_tag = "from behind, backside view, ass, back view:1.4"
        cn_strength = 0.55  # Защита пальцев от мутаций по спецификации Civitai
        search_pattern = os.path.join(comfy_input_dir, "backside_*.png")
    elif category == "sitting":
        pose_tag = "sitting down, relaxed posture"
        cn_strength = 0.55
        search_pattern = os.path.join(comfy_input_dir, "sitting_*.png")
    elif category == "laying":
        pose_tag = "laying down, completely relaxed, sensual pose"
        cn_strength = 0.55
        search_pattern = os.path.join(comfy_input_dir, "laying_*.png")
    else:
        # Спокойный дефолтный ракурс
        pose_tag = "standing, beautiful symmetric stance"
        cn_strength = 0.0  # Гасим влияние OpenPose в 0, чтобы дать модели свободу, если нет экшена
        search_pattern = os.path.join(comfy_input_dir, "standing_pack_*.png")

    # Безопасно нормализуем пути под Windows-архитектуру ComfyUI
    search_pattern = os.path.normpath(search_pattern)
    pose_files = glob.glob(search_pattern)
    
    # Инженерная каскадная страховка по твоей схеме
    if not pose_files and category == "backside":
        pose_files = glob.glob(os.path.join(comfy_input_dir, "backside_heavy_*.png"))
    if not pose_files:
        pose_files = glob.glob(os.path.join(comfy_input_dir, "standing_pack_*.png"))
    if not pose_files:
        pose_files = glob.glob(os.path.join(comfy_input_dir, "*.png"))
    if not pose_files:
        pose_files = glob.glob(os.path.join(comfy_input_dir, "*.jpg"))

    if not pose_files:
        print(Fore.RED + "[POSE] КРИТИЧЕСКАЯ ОШИБКА: Директория input пуста!")
        return "dance_01.png", "standing", 0.0

    # Выбор случайного кадра из отфильтрованной корзины
    chosen_full_path = random.choice(pose_files)
    chosen_filename = os.path.basename(chosen_full_path)
    
    print(Fore.RED + f"[POSE] Конвейер подчинен. Выдан файл: {chosen_filename} | Сила CN: {cn_strength}")
    return chosen_filename, pose_tag, cn_strength


