"""透明无边框悬浮窗口：置顶、可拖拽、接收文件拖放、右键菜单。"""

from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QPainter, QAction
from PySide6.QtWidgets import QMainWindow, QMenu

from animation import AnimationController, AnimState
from file_handler import extract_file_paths, launch_claude
from pixel_cat import draw_frame, CELL_SIZE


WINDOW_SIZE = 32 * CELL_SIZE  # 192x192


class PetWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self._drag_offset = QPoint()
        self._setup_window()
        self._setup_animation()
        self._setup_menu()

    # ── 窗口设置 ──────────────────────────────

    def _setup_window(self):
        self.setWindowTitle("Desktop Pet")
        self.setFixedSize(WINDOW_SIZE, WINDOW_SIZE)
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAcceptDrops(True)

    # ── 动画 ──────────────────────────────────

    def _setup_animation(self):
        self._anim = AnimationController(self)
        self._anim.frame_changed.connect(self.update)

    # ── 右键菜单 ──────────────────────────────

    def _setup_menu(self):
        self._menu = QMenu(self)
        exit_action = QAction("退出", self)
        exit_action.triggered.connect(self.close)
        self._menu.addAction(exit_action)

    # ── 绘制 ──────────────────────────────────

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, False)
        frame = self._anim.current_frame()
        draw_frame(painter, frame)

    # ── 窗口拖拽 ──────────────────────────────

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_offset)

    # ── 文件拖放 ──────────────────────────────

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        paths = extract_file_paths(event.mimeData())
        if not paths:
            return
        self._anim.start_eating()
        for path in paths:
            launch_claude(path)

    # ── 右键菜单 ──────────────────────────────

    def contextMenuEvent(self, event):
        self._menu.popup(event.globalPos())
