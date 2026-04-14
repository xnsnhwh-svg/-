import json
import argparse
from datetime import datetime

def check_alerts(submissions, profiles):
    alerts = []
    
    # 1. Learning Blocks: Only check non-announcement style submissions or messages
    # In this context, we check if the content has strong negative signals
    negative_signals = [r"不懂", r"不会", r"报错", r"运行不了", r"无法安装", r"请求帮助"]
    
    for s in submissions:
        # Simple heuristic: if it's too long (>200 chars), it's likely an announcement/instruction
        if len(s['content']) > 200:
            continue
            
        content_lower = s['content'].lower()
        for signal in negative_signals:
            if signal in content_lower:
                alerts.append({
                    "type": "learning_block",
                    "student": s['student'],
                    "message": f"{s['student']} 提交中包含求助信号: '{s['content'][:50]}...'"
                })
                break
    
    # 2. Silent Students: No messages in the dataset (if we had a full student list)
    # For now, let's flag students with only 1 message
    for p in profiles:
        if p['msg_count'] == 1:
            alerts.append({
                "type": "low_activity",
                "student": p['nickname'],
                "message": f"{p['nickname']} 仅有一条发言，建议关注活跃度。"
            })
            
    return alerts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submissions', required=True)
    parser.add_argument('--profiles', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    with open(args.submissions, 'r', encoding='utf-8') as f:
        submissions = json.load(f)
    with open(args.profiles, 'r', encoding='utf-8') as f:
        profiles = json.load(f)

    alerts = check_alerts(submissions, profiles)
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(alerts, f, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
