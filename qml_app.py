from pathlib import Path
import sys
from PySide6.QtGui import QGuiApplication, QFontDatabase
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QUrl
import os


def main_qml() -> int:
    # Use a non-native Qt Quick Controls style so we can customize controls (Toggle, Switch, etc.)
    os.environ.setdefault('QT_QUICK_CONTROLS_STYLE', 'Basic')
    app = QGuiApplication(sys.argv)
    font = Path(__file__).parent / "assets" / "fonts" / "Inter-Variable.ttf"
    if font.exists():
        font_id = QFontDatabase.addApplicationFont(str(font))
        print(f"Tried loading font {font}, id={font_id}")
    else:
        print(f"Font not found: {font}")
    engine = QQmlApplicationEngine()
    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    # Ensure relative imports in QML resolve: switch working directory to the qml folder
    os.chdir(str(qml_file.parent))
    engine.addImportPath(str(qml_file.parent))
    engine.load(QUrl.fromLocalFile(str(qml_file)))
    if not engine.rootObjects():
        # print any QML errors for debugging
        for e in engine.errors():
            print(e.toString())
        return -1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main_qml())
