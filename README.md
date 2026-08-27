# PMSystem

PMSystem 是一个 **Windows 本地优先（local-first）的个人密码管理器**。
所有数据保存在本机 SQLite 数据库中，不依赖云端服务。

技术栈：

- Python
- PySide6（GUI）
- SQLite（存储，标准库 `sqlite3`）
- pytest（测试）
- Git（版本管理）
- 未来使用 PyInstaller 打包为 Windows 桌面应用

## 当前开发阶段

**阶段：项目初始化（Stage 0）**

当前只完成了项目骨架：目录结构、基础包、最小可运行界面与测试环境。
**尚未进入任何密码管理功能的开发。**

## 当前已经实现

- 分层目录结构（UI / Services / Security / Storage / Core / Utils）
- Python 包基础文件（`app/` 及各子包）
- 依赖声明（`pyproject.toml`，仅包含 PySide6 与 pytest）
- 最小可运行的 PySide6 界面：显示 `PMSystem` 与 `Project initialized successfully.`
- 最基本的 pytest 冒烟测试，验证测试环境可正常运行
- 架构与开发规范文档（`docs/`）

## 当前明确没有实现

以下功能在**当前阶段均未实现，也不在本阶段范围内**：

- ❌ 密码加密 / 解密逻辑（不包含任何真实密码学实现）
- ❌ 密码库 / 保险库（Vault）
- ❌ 主密码（Master Password）
- ❌ 恢复密钥（Recovery Key）
- ❌ 云同步
- ❌ 备份
- ❌ 任何实际密码条目管理功能

## 环境准备

```powershell
# 创建虚拟环境（如尚未创建）
python -m venv .venv

# 激活虚拟环境并安装依赖
.\.venv\Scripts\activate
pip install -e ".[dev]"
```

## 运行应用

```powershell
python -m app.main
```

应看到一个标题为 `PMSystem` 的窗口，其中显示：

```
PMSystem
Project initialized successfully.
```

## 运行测试

```powershell
python -m pytest
```

所有测试通过即表示测试环境正常。

## 文档

- [docs/architecture.md](docs/architecture.md) — 分层架构说明
- [docs/development.md](docs/development.md) — 开发规范（含 AI 辅助开发规则）
