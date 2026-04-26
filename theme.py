import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPalette


ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")


def configure_qt_for_light_mode():
    # Force Qt to use a consistent widget style instead of inheriting OS dark widgets.
    os.environ["QT_STYLE_OVERRIDE"] = "Fusion"


def apply_light_theme(app):
    app.setStyle("Fusion")

    palette = QPalette()
    palette.setColor(QPalette.Window, QColor("#f6f4ef"))
    palette.setColor(QPalette.WindowText, QColor("#21332c"))
    palette.setColor(QPalette.Base, QColor("#fffdf7"))
    palette.setColor(QPalette.AlternateBase, QColor("#eef5f1"))
    palette.setColor(QPalette.ToolTipBase, QColor("#fffdf7"))
    palette.setColor(QPalette.ToolTipText, QColor("#21332c"))
    palette.setColor(QPalette.Text, QColor("#21332c"))
    palette.setColor(QPalette.Button, QColor("#e8f2ec"))
    palette.setColor(QPalette.ButtonText, QColor("#21332c"))
    palette.setColor(QPalette.BrightText, QColor("#ffffff"))
    palette.setColor(QPalette.Link, QColor("#315c4b"))
    palette.setColor(QPalette.Highlight, QColor("#d9b44a"))
    palette.setColor(QPalette.HighlightedText, QColor("#21332c"))

    palette.setColor(QPalette.Disabled, QPalette.Text, QColor("#7a7a7a"))
    palette.setColor(QPalette.Disabled, QPalette.ButtonText, QColor("#7a7a7a"))
    palette.setColor(QPalette.Disabled, QPalette.WindowText, QColor("#7a7a7a"))

    app.setPalette(palette)

    style_hints = app.styleHints()
    if hasattr(style_hints, "setColorScheme") and hasattr(Qt, "ColorScheme"):
        style_hints.setColorScheme(Qt.ColorScheme.Light)


def build_spinbox_stylesheet():
    up_arrow = os.path.join(ASSETS_DIR, "spinbox-up.svg").replace("\\", "/")
    down_arrow = os.path.join(ASSETS_DIR, "spinbox-down.svg").replace("\\", "/")

    return f"""
        QSpinBox {{
            background-color: #fffdf7;
            border: 1px solid #d7d8ce;
            border-radius: 4px;
            color: #21332c;
            padding: 4px 24px 4px 4px;
        }}
        QSpinBox::up-button {{
            subcontrol-origin: border;
            subcontrol-position: top right;
            width: 20px;
            background-color: #e8f2ec;
            border-left: 1px solid #d7d8ce;
            border-top-right-radius: 4px;
            border-bottom: 1px solid #d7d8ce;
        }}
        QSpinBox::down-button {{
            subcontrol-origin: border;
            subcontrol-position: bottom right;
            width: 20px;
            background-color: #e8f2ec;
            border-left: 1px solid #d7d8ce;
            border-bottom-right-radius: 4px;
        }}
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
            background-color: #dce8e1;
        }}
        QSpinBox::up-arrow {{
            image: url({up_arrow});
            width: 10px;
            height: 6px;
        }}
        QSpinBox::down-arrow {{
            image: url({down_arrow});
            width: 10px;
            height: 6px;
        }}
    """
