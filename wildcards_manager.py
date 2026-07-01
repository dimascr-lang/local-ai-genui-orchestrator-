# wildcards_manager.py
import os
import random
from colorama import Fore

WILDCARDS_DIR = os.path.join(os.path.dirname(__file__), "wildcards")

def get_preset_from_file(filename, bot_reply_text):
    """
    Умный радар диких пресетов. 
    Ищет короткие русские триггеры внутри ответа Ollama.
    Если находит — отдает чистую английскую часть для ComfyUI.
    Если триггеров нет — возвращает пустую строку, чтобы не менять текущий облик персонажа случайным образом.
    """
    file_path = os.path.join(WILDCARDS_DIR, f"{filename}.txt")
    
    if not os.path.exists(file_path):
        print(Fore.RED + f"[WILDCARDS] ОШИБКА: Файл {filename}.txt отсутствует!")
        return ""
        
    with open(file_path, "r", encoding="utf-8") as f:
        # Читаем строки, убираем комментарии и пустые пробелы
        lines = [line.strip() for line in f.readlines() if line.strip() and not line.startswith("#")]
        
    if not lines:
        return ""
        
    text_lower = bot_reply_text.lower()
    
    # Каждая строка в файле должна быть в формате: триггер:английские_теги
    # Пример в outfits.txt: сарафан: wearing traditional slavic sarafan, linen dress
    # Пример в emotions.txt: улыбается: sweet innocent smile, happy expression
    for line in lines:
        if ":" in line:
            trigger, tags = line.split(":", 1)
            trigger = trigger.strip().lower()
            
            # Если короткое слово-триггер из файла затесалось в художественный текст Ollama
            if trigger in text_lower:
                print(Fore.GREEN + f"[WILDCARDS] Поймали триггер '{trigger}' в файле {filename}.txt -> Применяем теги")
                return tags.strip()
                
    # ВАЖНО: Если точного триггера в тексте нет, мы больше НЕ берем random.choice!
    # Мы возвращаем пустую строку, чтобы Серафина оставалась в том, в чем была, и не меняла лицо хаотично.
    return ""


