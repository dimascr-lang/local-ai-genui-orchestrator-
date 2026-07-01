# templates.py (Gold Edition v7.5 - Total Black Screen Fix)
import os
import time

def render_cinematic_page(location_name="Избушка Серафины", chat_text="...", current_bg="/static/environments/izba.png", face_url="/static/outputs/face_avatar.png", mini_pose_url="/static/outputs/mini_pose.png"):
    """
    Динамически считывает изолированные файлы фронтенда из папки web_ui,
    инжектирует в них живые переменные и собирает чистый HTML без f-строк.
    """
    ui_dir = "./web_ui"
    timestamp = int(time.time())
    
    # 1. Читаем файлы фронтенда с диска
    with open(os.path.join(ui_dir, "layout.html"), "r", encoding="utf-8") as f:
        layout = f.read()
        
    with open(os.path.join(ui_dir, "style.css"), "r", encoding="utf-8") as f:
        style = f.read()
        
    with open(os.path.join(ui_dir, "engine.js"), "r", encoding="utf-8") as f:
        engine = f.read()

    # 2. ШАБЛОНИЗАЦИЯ ЯДРА (Замена строгих маркеров)
    layout = layout.replace("{{ location_name }}", str(location_name))
    layout = layout.replace("{{ chat_text }}", str(chat_text))
    layout = layout.replace("{{ current_bg }}", f"{current_bg}?v={timestamp}")
    layout = layout.replace("{{ face_url }}", f"{face_url}?v={timestamp}")
    layout = layout.replace("{{ mini_pose_url }}", f"{mini_pose_url}?v={timestamp}")
    layout = layout.replace("{{ timestamp }}", str(timestamp))

    # 3. БЕЗОПАСНАЯ СБОРКА МОНОЛИТА (Используем текстовые маркеры-контейнеры)
    base_html = (
        "<!DOCTYPE html>\n<html lang='ru'>\n<head>\n"
        "<meta charset='utf-8'>\n<title>Crystal RPG TV Edition</title>\n"
        "<style>\n[STYLE_PLACEHOLDER]\n</style>\n</head>\n"
        "<body>\n[LAYOUT_PLACEHOLDER]\n"
        "<script>\n[ENGINE_PLACEHOLDER]\n</script>\n</body>\n</html>"
    )
    
    # Склеиваем финальный пакет через прямую текстовую замену без f-костылей
    full_template = base_html.replace("[STYLE_PLACEHOLDER]", style)
    full_template = full_template.replace("[LAYOUT_PLACEHOLDER]", layout)
    full_template = full_template.replace("[ENGINE_PLACEHOLDER]", engine)
    
    return full_template

HTML_TEMPLATE = ""
