"""桌面橘猫像素宠物 —— 入口。"""

import sys

from PySide6.QtWidgets import QApplication
from pet_window import PetWindow


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    pet = PetWindow()
    pet.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
