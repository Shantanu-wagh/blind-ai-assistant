# Shared state between ui.py and main.py
ui_instance = None

def set_ui(ui):
    global ui_instance
    ui_instance = ui

def get_ui():
    return ui_instance