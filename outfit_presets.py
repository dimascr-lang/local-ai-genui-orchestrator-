# outfit_presets.py

OUTFIT_MATRIX = {
    "сарафан": "wearing traditional slavic sarafan, detailed embroidery, long linen dress",
    "плать": "wearing a beautiful medieval fantasy dress, soft fabric, elegant gown",
    "рубах": "wearing a white linen peasant shirt, loose sleeves, rustic attire",
    "кофт": "wearing a warm knitted cozy sweater, oversized clothing",
    "плащ": "wearing a travel hooded cloak, fantasy cape, shoulder wrap",
    "фартук": "wearing a linen kitchen apron over a dress, house attire",
}

def get_outfit_tags(text_reply):
    """Автоматически переодевает Серафину на основе текста ролевого отыгрыша"""
    text_lower = text_reply.lower()
    
    # Базовая одежда по умолчанию (её каноничный сарафан)
    chosen_tags = "wearing traditional slavic sarafan, detailed dress"
    
    for trigger, tags in OUTFIT_MATRIX.items():
        if trigger in text_lower:
            chosen_tags = tags
            print(f"[ПРЕСЕТ ОДЕЖДЫ]: Поймали триггер '{trigger}' -> Серафина переоделась в: {tags}")
            break
            
    return chosen_tags

