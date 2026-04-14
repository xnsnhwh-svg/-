import os
import time
import subprocess
from datetime import datetime

# 配置路径
PROJECT_DIR = r"C:\Users\尹镇宇\Desktop\挑战\C8_wechat_class_manager"
BRIDGE_SCRIPT = os.path.join(PROJECT_DIR, "wechat_bridge.py")
CLASSIFIER_SCRIPT = os.path.join(PROJECT_DIR, "skills", "msg-classifier", "classifier.py")

def watch_and_process():
    """
    Watcher Agent: 定期拉取新消息并触发分类
    """
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Watcher Agent 启动，正在监控微信数据...")
    
    # 1. 触发数据桥接 (Level 1)
    print("[Watcher] 步骤 1: 正在拉取最新消息流...")
    subprocess.run(f'python "{BRIDGE_SCRIPT}" --output messages.jsonl', shell=True, cwd=PROJECT_DIR)
    
    # 2. 触发意图分类 (Level 2)
    print("[Watcher] 步骤 2: 正在进行增量意图识别...")
    subprocess.run(f'python "{CLASSIFIER_SCRIPT}" --input messages.jsonl --output classified.jsonl', shell=True, cwd=PROJECT_DIR)
    
    print("[Watcher] 处理完成，数据已就绪供 Alert/Report 引擎消费。")

if __name__ == "__main__":
    # Level 4 要求独立运行
    watch_and_process()
