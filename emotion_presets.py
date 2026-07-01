# emotion_presets.py

EMOTION_MATRIX = {
    "улыб": "slight_smile, open_mouth, happy, cheerful, kind_expression",
    "смущ": "blushing, rosy_cheeks, embarrassed, shy_expression, looking_down",
    "красн": "heavy_blushing, flushed_face, cute_embarrassment",
    "зл": "angry, scowl, annoyed, furrowed_brow, glaring_eyes",
    "серд": "furious, angry_expression, upset, pouty_lips",
    "груст": "sad, downcast_eyes, melancholy_expression, tear_in_eye",
    "задум": "thoughtful_expression, looking_away, resting_chin_on_hand, pensive",
    "испуг": "scared, wide_eyes, surprised, shocked_expression",
    "озор": "winking, playful_smile, mischievous_expression, teasing",
    "удив": "surprised, open_mouth_surprise, wide_eyes",
}

def get_emotion_tags(text_reply):
    """Сканирует текст Серафины и вытаскивает теги эмоций под Pony XL"""
    text_lower = text_reply.lower()
    
    # По умолчанию Серафина спокойна и мила
    chosen_tags = "neutral_expression, soft_eyes, calm"
    
    for trigger, tags in EMOTION_MATRIX.items():
        if trigger in text_lower:
            chosen_tags = tags
            print(f"[ПРЕСЕТ МИМИКИ]: Поймали триггер '{trigger}' -> Выставлены теги: {tags}")
            break # Берем первую совпавшую эмоцию
            
    return chosen_tags



