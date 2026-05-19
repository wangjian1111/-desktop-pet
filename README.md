# 桌面橘猫像素宠物

一个 Windows 桌面悬浮宠物应用：像素风橘猫，空闲时播放打盹动画，接受文件拖拽"投喂"，自动唤出 PowerShell 执行 `claude <文件路径>` 命令。

## 效果

- 桌面置顶显示一只像素橘猫，背景完全透明
- 空闲时自动循环播放打盹动画
- 拖拽文件到猫身上触发进食动画，随后弹出 PowerShell 并自动执行 `claude <文件路径>`
- 鼠标拖拽可移动猫的位置，右键菜单可退出

## 技术栈

- Python 3.13 + PySide6
- QPainter 逐像素绘制 + QTimer 帧切换
- 透明无边框置顶窗口

## 快速开始

```bash
# 安装依赖
pip install PySide6

# 启动
python main.py
```

## 项目结构

```
├── main.py              # 入口，启动 QApplication
├── pet_window.py        # 透明无边框窗口，置顶、拖拽、文件拖放、右键菜单
├── pixel_cat.py         # 橘猫像素帧数据（5 帧空闲 + 6 帧进食）+ 绘制函数
├── animation.py         # 动画状态机（IDLE / EATING），QTimer 帧切换
└── file_handler.py      # 拖拽文件路径提取，启动 PowerShell 执行 claude
```

## 架构

```
main.py
  └── PetWindow (pet_window.py)
        ├── AnimationController (animation.py)
        │     └── pixel_cat.py  (帧数据 + draw_frame)
        └── file_handler.py  (文件拖放 → PowerShell)
```

- **pixel_cat.py**：32×32 像素帧数据（0-7 颜色索引），`draw_frame()` 用 QPainter.fillRect 逐格绘制，每格 6px 放大
- **animation.py**：状态机驱动，IDLE 循环 5 帧（300/300/400/400/300ms），EATING 顺序播放 6 帧（200ms/帧），播完自动切回 IDLE
- **pet_window.py**：QMainWindow + WA_TranslucentBackground + FramelessWindowHint + WindowStaysOnTopHint，重写 paintEvent/mousePressEvent/mouseMoveEvent/dragEnterEvent/dropEvent/contextMenuEvent
- **file_handler.py**：QMimeData.urls → QUrl.toLocalFile → subprocess.Popen 启动 PowerShell 执行 claude

## 橘猫配色

| 索引 | 色值 | 用途 |
|------|------|------|
| 1 | `#E8943A` | 橙色主色（身体） |
| 2 | `#F5D690` | 浅黄（腹部/下巴） |
| 3 | `#C47A2B` | 深橙（虎斑纹） |
| 4 | `#FFFFFF` | 白色（爪子/眼睛高光） |
| 5 | `#1A1A1A` | 深灰（眼睛/鼻子） |
| 6 | `#F4A8B0` | 粉色（耳朵内侧） |
| 7 | `#8B5E3C` | 棕色（虎斑深纹/尾巴条纹） |

## 自定义

- **修改猫咪外观**：编辑 `pixel_cat.py` 中 `_parse()` 的 32×32 字符串矩阵，0-7 数字对应配色索引
- **修改 Claude CLI 路径**：编辑 `file_handler.py` 中的 `CLAUDE_CLI` 变量
- **调整动画速度**：修改 `pixel_cat.py` 中的 `IDLE_INTERVALS` 和 `EATING_INTERVALS`（毫秒）
