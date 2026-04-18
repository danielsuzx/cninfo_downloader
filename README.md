# CNINFO Engine: 巨潮资讯报告自动化下载利器 🚀

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**CNINFO Engine** 是一款专为金融分析师、投资者和数据科学家设计的工程化工具。它能根据你提供的上市公司名称，自动检索、筛选并下载最新的年度报告或半年度报告全文，彻底告别在巨潮资讯网上手动翻阅、误下摘要的低效操作。

---

## ✨ 核心特性 (Key Features)

- **🔍 零配置映射**：无需手动查询 `orgId` 或股票代码。输入“公司简称”即可通过模糊搜索接口自动定位目标。
- **📅 自动“孰新”逻辑**：程序自动对比时间线，优先锁定当前时间点下最新的 FY（年报）或 H1（半年报）。
- **🚫 深度排除摘要**：内置标题正则解析，100% 过滤那些“只有几页”的公告摘要，只下载含金量最高的全文 PDF。
- **⚡ 异步高性能**：基于 `httpx` 异步架构，支持流式下载，在保证下载效率的同时具备极高的稳定性。
- **🛠 工程化标准**：采用 Pydantic 数据建模及 Loguru 日志追溯，具备严谨的错误处理和重试机制。

---

## 🚀 快速上手 (Quick Start)

### 1. 环境准备
确保你的系统中已安装 Python 3.10 或更高版本。

```bash
# 克隆仓库
git clone https://github.com/your-username/cninfo_downloader.git
cd cninfo_downloader

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置存储路径
在 `src/config.py` 中修改 `DOWNLOAD_DIR` 为你期望的保存位置：
```python
DOWNLOAD_DIR = r"D:\Downloads"  # 默认为 D 盘下载文件夹
```

### 3. 开始执行
只需一行命令，即可下载多家公司的最新报告：

```bash
python main.py 深南电路 宁德时代 三花智控
```

---

## 📁 目录结构
```text
.
├── src/
│   ├── config.py      # 全局配置（API 地址、保存路径等）
│   ├── models.py      # 数据模型声明
│   ├── mapper.py      # 公司身份映射逻辑
│   ├── searcher.py    # 公告检索与“孰新”过滤逻辑
│   └── downloader.py  # 异步 PDF 下载器
├── main.py            # CLI 入口程序
└── requirements.txt   # 依赖清单
```

---

## ⚖️ 免责声明 (Disclaimer)

1. 本工具仅用于学术研究或个人数据备份，请勿用于大规模高频采集，以免对巨潮资讯网服务器造成不必要的负担。
2. 使用本工具时请严格遵守巨潮资讯网的相关服务协议。
3. 作者不对因使用本工具导致的任何法律纠纷或数据泄露承担责任。

---

## 🤝 贡献与反馈
如果你发现了 Bug 或有更好的功能建议，欢迎提交 **Issue** 或 **Pull Request**。

---

## 🌟 如果这个项目帮到了你，请给一个 Star！
你的支持是我持续优化的动力。
