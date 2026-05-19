"""文件拖放处理：从 QMimeData 提取路径，启动 PowerShell 执行 claude 命令。"""

import subprocess

CLAUDE_CLI = r"C:\Users\wangjian\AppData\Roaming\npm\claude.cmd"


def extract_file_paths(mime_data):
    """从 QMimeData 中提取本地文件绝对路径列表。"""
    paths = []
    for url in mime_data.urls():
        path = url.toLocalFile()
        if path:
            paths.append(path)
    return paths


def launch_claude(file_path):
    """启动 PowerShell 窗口并执行 claude <文件路径>。"""
    cmd = f'"{CLAUDE_CLI}" "{file_path}"'
    subprocess.Popen(
        ["powershell.exe", "-NoExit", "-Command", cmd],
        creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, "CREATE_NO_WINDOW") else 0,
    )
