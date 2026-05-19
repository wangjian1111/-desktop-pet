# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

Windows 桌面悬浮宠物应用：像素风橘猫，空闲时播放打盹动画，接受文件拖拽"投喂"，自动唤出 PowerShell 执行 `claude <文件路径>` 命令。

## 技术栈

- Python 3.13.9 + PySide6（透明无边框窗口、拖拽、菜单）
- 像素动画：QPainter 逐像素绘制 + QTimer 帧切换
- Claude CLI 路径：`C:\Users\wangjian\AppData\Roaming\npm\claude.cmd`

## 常用命令

```bash
# 安装依赖
pip install PySide6

# 启动应用
python main.py
```

## 项目结构

```
desktop_pet/
├── main.py              # 入口，启动 QApplication
├── pet_window.py        # 透明无边框窗口，置顶、拖拽、右键菜单
├── pixel_cat.py         # 橘猫像素数据（多帧），逐像素绘制
├── animation.py         # 动画状态机（空闲/进食），帧切换
└── file_handler.py      # 获取拖拽文件路径，打开 PowerShell 执行 claude
```

## 核心架构

### 窗口层 (pet_window.py)
- QMainWindow，`WA_TranslucentBackground` + `FramelessWindowHint` + `WindowStaysOnTopHint`
- 窗口约 200×200 像素，背景完全透明，只显示猫咪本体
- `mousePressEvent`/`mouseMoveEvent` 实现拖动
- `dragEnterEvent`/`dragMoveEvent`/`dropEvent` 接收文件拖拽
- `contextMenuEvent` 弹出右键退出菜单

### 渲染层 (pixel_cat.py)
- 每帧为 32×32 二维列表，值对应颜色索引（0=透明, 1-7=各部位颜色）
- QPainter 在 paintEvent 中逐格绘制，每格 6px 放大
- 5 帧空闲动画 + 6 帧进食动画，像素数据 hardcode 在 Python 列表中

### 动画控制 (animation.py)
- 状态机：IDLE / EATING 两种状态
- QTimer 驱动帧切换，触发窗口 repaint
- 空闲动画循环播放（帧间隔 300-400ms），进食动画播完自动切回 IDLE

### 文件处理 (file_handler.py)
- 解析 QMimeData 中的本地文件 URL → Windows 路径
- `subprocess.Popen` 启动 `powershell.exe -NoExit -Command "claude '<文件路径>'"`
- 投喂流程：dropEvent → 触发进食动画 → 动画播完后启动 PowerShell

### 橘猫配色
| 索引 | 颜色 | 用途 |
|------|------|------|
| 0 | transparent | 背景透明 |
| 1 | #E8943A | 橙色主色（身体） |
| 2 | #F5D690 | 浅黄（腹部/下巴） |
| 3 | #C47A2B | 深橙（虎斑纹） |
| 4 | #FFFFFF | 白色（爪子/眼睛高光） |
| 5 | #1A1A1A | 深灰（眼睛/鼻子轮廓） |
| 6 | #F4A8B0 | 粉色（耳朵内侧） |
| 7 | #8B5E3C | 棕色（虎斑深纹） |
