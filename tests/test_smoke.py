"""基础冒烟测试：确认 pytest 测试环境与项目骨架可正常工作。

说明：
- 这是当前阶段最基本的测试，用于验证环境配置、包结构与 UI 模块可导入。
- 在导入 PySide6 之前先设置离屏渲染，保证测试可在无显示器环境下运行。
"""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import app


def test_app_package_has_version() -> None:
    assert app.__version__


def test_package_modules_importable() -> None:
    """所有计划中的子包都应可以导入。"""
    import app.core  # noqa: F401
    import app.security  # noqa: F401
    import app.services  # noqa: F401
    import app.storage  # noqa: F401
    import app.ui  # noqa: F401
    import app.utils  # noqa: F401


def test_main_window_constructs() -> None:
    """在离屏模式下可以创建主窗口并设置标题。"""
    from PySide6.QtWidgets import QApplication

    from app.ui.main_window import MainWindow

    qt_app = QApplication.instance() or QApplication([])
    window = MainWindow()
    try:
        assert window.windowTitle() == "PMSystem"
        assert window.centralWidget() is not None
    finally:
        window.close()
