# translator.py
import re
import requests
from colorama import Fore

def translate_to_english(russian_context):
    """
    100% ЛОКАЛЬНЫЙ ИИ-ПЕРЕВОДЧИК В ТЕГИ (v7.5 Gold Edition)
    Вытаскивает действия из *звездочек*, прогоняет через Ollama для генерации
    чистых Danbooru-тегов для Pony XL и DreamShaper. Полный Offline режим.
    """
    try:
        if not russian_context.strip():
            return "1girl, solo"
            
        print(Fore.YELLOW + "[TRANSLATOR] Извлекаю концентрат физических действий...")
        
        # 1. Парсинг текста между звездочками *текст*
        actions = re.findall(r'\*(.*?)\*', russian_context)
        if actions:
            russian_pure_action = ", ".join(actions).strip()
        else:
            russian_pure_action = russian_context.strip()
            
        if not russian_pure_action:
            return "1girl, solo"

        # 2. ОФЛАЙН-ПЕРЕВОД И ПЕРЕВОД В ТЕГИ ЧЕРЕЗ СУЩЕСТВУЮЩУЮ OLLAMA
        # Используем твою же запущенную Олламу, чтобы не грузить систему внешними библиотеками
        system_instruction = (
            "You are an expert translator from Russian RPG text to English Danbooru image generation tags. "
            "Convert the user action into raw, short, comma-separated Danbooru tags for Stable Diffusion. "
            "Do not write full sentences. Do not write intros. Output ONLY comma-separated tags. "
            "Example input: 'сидит на деревянном стуле и грустно смотрит' -> Output: 'sitting on wooden chair, sad, looking at viewer'"
        )
        
        optimized_action = ""
        try:
            ollama_response = requests.post("http://localhost:11434/api/chat", json={
                "model": "gemma4-uncensored:latest", 
                "messages": [
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": f"Convert to tags: '{russian_pure_action}'"}
                ],
                "stream": False,
                "options": {
                    "temperature": 0.2, # Низкая температура для строгого следования формату
                    "num_predict": 30   # Жесткое ограничение длины, заменяющее срез слов
                }
            }, timeout=3.5) # Быстрый таймаут, чтобы игра не зависала
            
            if ollama_response.status_code == 200:
                raw_tags = ollama_response.json().get("message", {}).get("content", "").strip()
                # Очищаем ответ от случайных кавычек и точек, которые ИИ мог поставить в конце
                optimized_action = raw_tags.replace('"', '').replace('.', '').strip()
        
        except Exception as ollama_err:
            print(Fore.RED + f"[TRANSLATOR] Оллама занята, включаю каскадный локальный словарь: {ollama_err}")

        # 3. КАСКАДНАЯ СТРАХОВКА: Если Ollama не ответила, используем быстрый локальный маппинг
        if not optimized_action:
            fallback_dict = {
                "улыб": "smiling, happy expression",
                "груст": "sad, look away",
                "сидит": "sitting down",
                "лежит": "laying down, relaxed",
                "спит": "sleeping, closed eyes",
                "обним": "hugging, arms around",
                "идет": "walking, dynamic movement",
                "бежит": "running, dynamic pose",
                "смотрит": "looking at viewer",
                "краснеет": "blushing, shy expression",
                "вздыхает": "sighing, thoughtful look"
            }
            tags_list = ["1girl", "solo"]
            action_lower = russian_pure_action.lower()
            for key, fallback_tag in fallback_dict.items():
                if key in action_lower:
                    tags_list.append(fallback_tag)
            optimized_action = ", ".join(tags_list)

        # 4. ФИНАЛЬНЫЙ СРЕЗ ПРЕДЛОГОВ И МУСОРА (Твоя оригинальная безопасная логика)
        action_words = optimized_action.split()
        if len(action_words) > 20:
            cutoff_words = action_words[:20]
            danger_endings = ["with", "and", "the", "a", "an", "on", "in", "at", "by", "of", "her", "his", "their"]
            while cutoff_words and cutoff_words[-1].lower().strip(",.") in danger_endings:
                cutoff_words.pop()
            optimized_action = " ".join(cutoff_words).strip(", ")

        print(Fore.CYAN + f"[TRANSLATOR] Физический контекст готов (Локальные ИИ-теги): {optimized_action}")
        return optimized_action
        
    except Exception as e:
        print(Fore.RED + f"[TRANSLATOR] КРИТИЧЕСКИЙ СБОЙ МОДУЛЯ: {e}")
        return "1girl, solo, traditional slavic clothing"

