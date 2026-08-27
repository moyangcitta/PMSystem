"""PMSystem 应用程序入口。

运行方式（在项目根目录下）：
    python -m app.main

当前阶段：仅启动一个最小窗口，显示项目名与初始化成功信息。
"""

import sys

from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow


def main() -> int:
    """创建并启动 PMSystem 主窗口，返回应用退出码。"""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
