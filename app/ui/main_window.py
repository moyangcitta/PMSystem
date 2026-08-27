"""PMSystem 主窗口。

当前阶段：仅显示项目名与初始化成功提示，不包含任何密码管理功能界面。
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QMainWindow, QVBoxLayout, QWidget

APP_TITLE = "PMSystem"
INIT_MESSAGE = "Project initialized successfully."


class MainWindow(QMainWindow):
    """PMSystem 主窗口。"""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(APP_TITLE)
        self.resize(480, 320)
        self._build_ui()

    def _build_ui(self) -> None:
        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)

        title_label = QLabel(APP_TITLE, central_widget)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        message_label = QLabel(INIT_MESSAGE, central_widget)
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(message_label)

        self.setCentralWidget(central_widget)
