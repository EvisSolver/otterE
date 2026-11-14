from pathlib import Path

from PySide6.QtCore import QTranslator
from PySide6.QtWidgets import QApplication


translator = None


# --- Language-Loader ---
def load_language(code):
    global translator
    app = QApplication.instance()

    if code == "en": # -- Returning base-eu-lang if 'en' is selected
        if translator is not None: # -- Checking if translator is not None
            app.removeTranslator(translator) # -- Removing to revent to 'en'
            translator = None # -- Making it 'None" for 100% changing the lang(btw if not then other lang)
        return True
    new_translator = QTranslator(app)

    file_name = Path(__file__).parent / "language_cfgs" / f"app_{code}.qm"

    if not new_translator.load(str(file_name)): # -- If config can't found the .qm-cfg-file
        print("Translation not found: ",file_name)
        return False
    if translator is not None: app.removeTranslator(translator) # -- Reset for the language change to take effect

    translator = new_translator # -- Initializing the new language
    app.installTranslator(translator) # -- Set Language
    return True