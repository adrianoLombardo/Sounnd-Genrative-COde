from pathlib import Path
import sys
from PySide6.QtGui import QGuiApplication, QFontDatabase
from PySide6.QtQml import QQmlApplicationEngine


def main_qml() -> int:
    app = QGuiApplication(sys.argv)
    font = Path(__file__).parent / "assets" / "fonts" / "Inter-Variable.ttf"
    if font.exists():
        QFontDatabase.addApplicationFont(str(font))
    engine = QQmlApplicationEngine()
    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(str(qml_file))
    if not engine.rootObjects():
        return -1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main_qml())
