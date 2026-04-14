# C8 Level 1: 数据桥接 (Bronze) - 安装与配置指南

## 概述
本项目实现了从微信聊天记录备份（Excel 格式）中提取、清洗并标准化群聊消息流的功能。

## 依赖安装
```bash
pip install openpyxl
```

## 使用方法
```bash
python wechat_bridge.py --group "精英20" --days 0 --output sample_output.jsonl
```
