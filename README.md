# RedNote Finance MCP 📊

小红书金融市场精美图文 MCP 服务 —— 一键获取最新金融市场数据，自动生成符合小红书审美的精美图文图片。

## ✨ 功能特点

- **自动获取金融数据**：A股指数、全球市场、热门板块、财经新闻
- **精美图片生成**：8 套主题配色、渐变背景、卡片式布局、涨跌配色
- **小红书最佳尺寸**：1080×1440（3:4 比例，小红书最推荐）
- **5-10 张图文**：封面 → A股指数 → 全球市场 → 热门板块 → 财经要闻 → 结尾页

## 🖼️ 生成图片示例

每次调用生成以下图片：

| 序号 | 内容 | 说明 |
|------|------|------|
| 1 | 封面页 | 日期 + 标题 + 概览 |
| 2 | A股主要指数 | 上证/深证/创业板/沪深300 |
| 3 | 全球市场指数 | 道琼斯/纳斯达克/标普500/恒生/日经 |
| 4 | 热门概念板块 | 涨幅排行 + 涨跌比可视化 |
| 5-9 | 财经要闻 | 每条新闻一页，含标题+摘要+来源 |
| 末尾 | 结尾页 | 免责声明 + 关注引导 |

## 🚀 快速开始

### 方式一：uvx 从 GitHub 拉取（推荐）

这是最简单的方式，无需手动克隆代码，`uvx` 会自动从 GitHub 拉取并运行。

#### 前置条件

安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)：

```bash
# macOS
brew install uv

# Linux/macOS 通用
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### MCP 客户端配置

在支持 MCP 的客户端（Trae IDE、Claude Desktop、Cursor 等）中添加以下配置：

**Trae IDE** — 编辑 `~/.trae/mcp_settings.json`：

```json
{
  "mcpServers": {
    "rednote-finance": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/<your-username>/RedNote_Finance",
        "rednote-finance-mcp"
      ]
    }
  }
}
```

**Claude Desktop** — 编辑 `~/Library/Application Support/Claude/claude_desktop_config.json`（macOS）：

```json
{
  "mcpServers": {
    "rednote-finance": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/<your-username>/RedNote_Finance",
        "rednote-finance-mcp"
      ]
    }
  }
}
```

> ⚠️ 请将 `<your-username>` 替换为你的 GitHub 用户名。

#### 指定分支或标签

```json
{
  "mcpServers": {
    "rednote-finance": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/<your-username>/RedNote_Finance@v0.1.0",
        "rednote-finance-mcp"
      ]
    }
  }
}
```

也支持分支名：

```json
"git+https://github.com/<your-username>/RedNote_Finance@main"
```

### 方式二：本地安装运行

```bash
# 克隆仓库
git clone https://github.com/<your-username>/RedNote_Finance.git
cd RedNote_Finance

# 安装依赖
pip install -e .

# 直接运行
rednote-finance-mcp
```

本地安装后，MCP 客户端配置：

```json
{
  "mcpServers": {
    "rednote-finance": {
      "command": "python3",
      "args": ["/path/to/RedNote_Finance/server.py"]
    }
  }
}
```

### 方式三：使用 uv run（无需安装）

```bash
git clone https://github.com/<your-username>/RedNote_Finance.git
cd RedNote_Finance
uv run server.py
```

MCP 客户端配置：

```json
{
  "mcpServers": {
    "rednote-finance": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/RedNote_Finance",
        "run",
        "server.py"
      ]
    }
  }
}
```

## 🔧 MCP 工具说明

### `generate_finance_images`

获取最新金融市场数据并生成小红书风格精美图文图片。

**参数**：无

**返回示例**：

```json
{
  "success": true,
  "message": "成功生成 9 张小红书风格金融市场图文图片",
  "image_count": 9,
  "image_paths": [
    "/path/to/output/01_cover.png",
    "/path/to/output/02_cn_indices.png",
    "/path/to/output/03_global_indices.png",
    "/path/to/output/05_news_1.png",
    "..."
  ],
  "data_summary": {
    "date": "2026年05月02日",
    "cn_indices_count": 4,
    "global_indices_count": 4,
    "news_count": 10,
    "sectors_count": 10
  }
}
```

### `get_finance_data`

仅获取最新金融市场数据（JSON 格式），不生成图片。

**参数**：无

**返回**：包含 A 股指数、全球指数、热门板块、财经新闻的 JSON 数据。

## 📊 数据来源

| 数据类型 | 来源 | 备选来源 |
|----------|------|----------|
| A股指数 | 新浪财经（akshare） | - |
| 全球指数 | 新浪财经（akshare） | - |
| 热门板块 | 东方财富概念板块 | 东方财富行业板块 → 新浪板块资金流 |
| 财经新闻 | 东方财富新闻 | 央视新闻 → 百度财经 |

所有数据源均内置多级降级策略，确保数据获取的稳定性。

## 🎨 主题配色

服务内置 8 套精美主题，每张图片自动轮换使用：

| 主题 | 主色调 | 风格 |
|------|--------|------|
| 粉红 | 🩷 温暖粉 | 甜美清新 |
| 蓝调 | 💙 沉稳蓝 | 专业信赖 |
| 绿意 | 💚 自然绿 | 清新活力 |
| 暖橙 | 🧡 温暖橙 | 温馨舒适 |
| 紫韵 | 💜 优雅紫 | 高贵典雅 |
| 青碧 | 🩵 清凉青 | 清爽宁静 |
| 玫红 | 🌹 热情红 | 活力四射 |
| 靛蓝 | 🔵 深邃蓝 | 沉稳大气 |

## 📁 输出目录

图片默认输出到项目目录下的 `output/` 文件夹：

```
output/
├── 01_cover.png           # 封面
├── 02_cn_indices.png      # A股指数
├── 03_global_indices.png  # 全球市场
├── 04_sectors_1.png       # 热门板块（如有数据）
├── 05_news_1.png          # 财经要闻 1
├── 05_news_2.png          # 财经要闻 2
├── ...
└── 06_ending.png          # 结尾页
```

## ⚠️ 免责声明

本服务生成的所有金融数据和信息仅供参考，不构成任何投资建议。投资有风险，入市需谨慎。

## 📄 License

MIT
