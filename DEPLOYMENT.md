# C8 WeChat Class Manager - 部署与使用指南 (Deployment)

## 📋 快速部署 (3分钟)

### 1. 准备环境
确保已安装 Python 3.8+ 并安装必要的依赖：
```bash
pip install openpyxl
```

### 2. 数据准备
- 使用 WeFlow 导出您的微信群消息为 Excel。
- 将文件重命名为 `群聊_AI+X实验班1群.xlsx`。
- 放置路径：`C:\Users\尹镇宇\Desktop\1\texts\`。

### 3. 一键启动审计 (手动)
您可以直接运行总控脚本：
```bash
python excel_audit.py
```

### 4. 开启闭环监控 (Level 4)
若需模拟 Watcher Agent 的定时监控，可以运行：
```bash
python watcher.py
```

## 📊 成果查看
- **即时周报**: 打开项目根目录下的 `report.md`。
- **管理看板**: 直接双击打开 `dashboard.html`，在大屏幕上进行数字化管理。
