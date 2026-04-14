# C8 WeChat Class Manager - 系统架构文档 (Architecture)

## 🏗️ 系统全景图
本系统是一个符合 Level 4 Platinum 标准的“闭环管理系统”，由四个核心引擎构成：

### 1. Watcher Agent (监控引擎)
- **脚本**: `watcher.py`
- **功能**: 负责定时监听微信导出目录，触发 `wechat_bridge.py` 进行数据桥接。
- **输出**: 标准化的 `messages.jsonl` 消息流。

### 2. Message Classifier (分类引擎)
- **脚本**: `skills/msg-classifier/classifier.py`
- **功能**: 基于关键词和正则进行多维度意图识别。
- **输出**: 标记有 `intent` 和 `challenge_ref` 的结构化数据。

### 3. Alert Engine (预警引擎)
- **脚本**: `skills/alert-engine/alert.py`
- **功能**: 主动检测异常。支持“低活跃度预警”和“学习阻碍信号识别”。
- **输出**: `alerts.json` 预警记录。

### 4. Report Engine (报告引擎)
- **脚本**: `skills/class-report/reporter.py`
- **功能**: 聚合所有审计数据，生成 Markdown 审计周报。
- **输出**: `report.md`。

---

## 🔄 闭环逻辑
微信群 (WeFlow 导出) ➔ **Watcher** (数据桥接) ➔ **Classifier** (理解意图) ➔ **Tracker/Profiler** (状态更新) ➔ **Alert** (异常检测) ➔ **Report** (报表呈现) ➔ **Dashboard** (可视化)
