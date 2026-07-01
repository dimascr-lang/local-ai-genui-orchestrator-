# core_logic.py
import os
import re
import glob
import random
from deep_translator import GoogleTranslator
from colorama import Fore, Style

# КРИСТАЛЬНАЯ МАТРИЦА ГЕОГРАФИИ
WORLD_MAP = {
    "izba": {
        "name": "Избушка Серафины",
        "bg_image": "/static/environments/izba.png",
        "system_lore": "Вы находитесь внутри уютной деревянной избушки Серафины. Трещат дрова в камине, пахнет сушеными травами. Атмосфера полного покоя.",
        "allowed_moves": {
            "reka": "/static/moves/to_reka.mp4",    
            "pole": "/static/moves/to_pole.mp4",    
            "pogreb": "/static/moves/to_pogreb.mp4" 
        }
    },
    "reka": {
        "name": "Берег реки",
        "bg_image": "/static/environments/reka.png",
        "system_lore": "Вы вышли на живописный берег прохладной реки. Вода тихо журчит, омывая камыши, над гладью воды стелется легкий утренний туман.",
        "allowed_moves": {
            "izba": "/static/moves/to_izba.mp4"     
        }
    },
    "pole": {
        "name": "Бескрайнее поле",
        "bg_image": "/static/environments/pole.png",
        "system_lore": "Вы стоите посреди огромного, бескрайнего поля, заросшего высокой золотистой рожью и пшеницей. Колосья плавно колышутся на ветру.",
        "allowed_moves": {
            "izba": "/static/moves/to_izba.mp4"     
        }
    },
    "pogreb": {
        "name": "Сырой погреб",
        "bg_image": "/static/environments/pogreb.png",
        "system_lore": "Вы спустились по скрипучей лестнице в темный, холодный каменный погреб под избой. Вокруг стоят дубовые бочки. Атмосфера уединения.",
        "allowed_moves": {
            "izba": "/static/moves/to_izba.mp4",    
            "les": "/static/moves/secret_tunnel.mp4" 
        }
    },
    "les": {
        "name": "Дремучий лес",
        "bg_image": "/static/environments/les.png",
        "system_lore": "Вы оказались в самой чаще густого, непроглядного и мрачного леса. Вековые сосны и ели плотно закрывают небо. Атмосфера древней мистики.",
        "allowed_moves": {
            "pogreb": "/static/moves/secret_tunnel.mp4" 
        }
    }
}

def translate_to_english(russian_context):
    """ВЕРНУЛИ НАЗАД: Твой оригинальный Google-переводчик со срезом до 20 слов"""
    try:
        if not russian_context.strip():
            return "1girl, solo"
            
        print(Fore.YELLOW + "[TRANSLATOR] Извлекаю концентрат физических действий...")
        actions = re.findall(r'\*(.*?)\*', russian_context)
        
        if actions:
            russian_pure_action = ", ".join(actions).strip()
        else:
            russian_pure_action = russian_context.strip()
            
        if not russian_pure_action:
            return "1girl, solo"

        # Честный Google перевод онлайн
        translated = GoogleTranslator(source='ru', target='en').translate(russian_pure_action)
        if not translated:
            return "1girl, solo"
            
        clean_text = translated.replace("Seraphina:", "").replace("Dima:", "").replace("Дима:", "")
        clean_text = clean_text.replace("\"", "").replace("'", "")
        clean_text = " ".join(clean_text.split())
        
        action_words = clean_text.split()
        if len(action_words) > 20:
            cutoff_words = action_words[:20]
            danger_endings = ["with", "and", "the", "a", "an", "on", "in", "at", "by", "of", "her", "his", "their"]
            while cutoff_words and cutoff_words[-1].lower().strip(",.") in danger_endings:
                cutoff_words.pop()
            optimized_action = " ".join(cutoff_words).strip(", ")
        else:
            optimized_action = clean_text.strip(", ")
        
        print(Fore.CYAN + f"[TRANSLATOR] Физический контекст готов (Google): {optimized_action}")
        return optimized_action
        
    except Exception as e:
        print(Fore.RED + f"[TRANSLATOR] ОШИБКА: {e}")
        return "1girl, solo, dynamic action"

def get_smart_pose(russian_text, comfy_input_dir):
    """Менеджер поз с жесткой выдачей категорий"""
    text = russian_text.lower()
    category = "standing"
    if any(w in text for w in ["попу", "анус", "ягодиц", "раздвину", "задом", "спиной", "прогиб", "ноги", "бедер"]): 
        category = "backside"
    elif any(w in text for w in ["сидит", "сел", "стул", "пенек", "кресло"]): 
        category = "sitting"
    elif any(w in text for w in ["лежит", "спит", "кровать", "пол", "сено", "диван"]): 
        category = "laying"

    if category == "backside": return "backside_01.png", "from behind, back view", 0.55
    if category == "sitting": return "sitting_01.png", "sitting down", 0.55
    if category == "laying": return "laying_01.png", "laying down", 0.55
    
    search_pattern = os.path.join(comfy_input_dir, f"poses/{category}_*.png")
    files = glob.glob(os.path.normpath(search_pattern))
    if files:
        return os.path.basename(random.choice(files)), "standing stance", 0.0
    return "dance_01.png", "standing", 0.0

def get_wildcard(filename, bot_reply_text):
    """Радар пресетов"""
    try:
        file_path = f"./wildcards/{filename}.txt"
        if not os.path.exists(file_path): return ""
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f.readlines() if l.strip() and not l.startswith("#")]
        text_lower = bot_reply_text.lower()
        for line in lines:
            if ":" in line:
                trigger, tags = line.split(":", 1)
                if trigger.strip().lower() in text_lower: return tags.strip()
        return ""
    except: return ""
