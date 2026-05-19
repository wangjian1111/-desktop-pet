"""动画状态机：IDLE（空闲循环）/ EATING（进食一次）。

QTimer 驱动帧切换，通过 signal 通知外部刷新。
"""

from enum import Enum, auto

from PySide6.QtCore import QObject, QTimer, Signal

from pixel_cat import IDLE_FRAMES, EATING_FRAMES, IDLE_INTERVALS, EATING_INTERVALS


class AnimState(Enum):
    IDLE = auto()
    EATING = auto()


class AnimationController(QObject):
    frame_changed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._state = AnimState.IDLE
        self._frame_index = 0
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._start_idle()

    # ── 公开接口 ─────────────────────────────

    def current_frame(self):
        """返回当前帧的像素矩阵。"""
        frames = self._current_frames()
        return frames[self._frame_index % len(frames)]

    def start_eating(self):
        """切换到进食动画，从第 0 帧开始播放一次。"""
        self._timer.stop()
        self._state = AnimState.EATING
        self._frame_index = 0
        self._timer.start(EATING_INTERVALS[0])
        self.frame_changed.emit()

    # ── 内部 ─────────────────────────────────

    def _current_frames(self):
        return IDLE_FRAMES if self._state == AnimState.IDLE else EATING_FRAMES

    def _tick(self):
        frames = self._current_frames()
        self._frame_index += 1

        if self._state == AnimState.EATING:
            if self._frame_index >= len(frames):
                self._start_idle()
                return
            self._timer.setInterval(EATING_INTERVALS[self._frame_index])
        else:
            self._frame_index %= len(frames)
            self._timer.setInterval(IDLE_INTERVALS[self._frame_index])

        self.frame_changed.emit()

    def _start_idle(self):
        """开始空闲动画循环。"""
        self._state = AnimState.IDLE
        self._frame_index = 0
        self._timer.start(IDLE_INTERVALS[0])
        self.frame_changed.emit()
