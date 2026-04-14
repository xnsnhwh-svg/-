import json
import argparse
import sys
import os
import re

SKILL_KEYWORDS = {
    'Python': [r'python', r'pip', r'py'],
    'WeChat API': [r'wechat-cli', r'chatlog', r'database'],
    'Git': [r'github', r'git', r'pull', r'push'],
    'Environment': [r'install', r'sudo', r'path', r'setup']
}

def profile_students(messages):
    profiles = {}
    for msg in messages:
        sender = msg.get('sender', {})
        student_name = sender.get('nickname', 'Unknown')
        content = msg.get('content', '').lower()
        timestamp = msg.get('timestamp')
        if student_name == 'Unknown' or '老师' in student_name: continue
        if student_name not in profiles:
            profiles[student_name] = {"nickname": student_name, "msg_count": 0, "skills": set(), "last_active": timestamp}
        p = profiles[student_name]
        p["msg_count"] += 1
        p["last_active"] = max(p["last_active"], timestamp)
        for skill, patterns in SKILL_KEYWORDS.items():
            if any(re.search(pattern, content) for pattern in patterns):
                p["skills"].add(skill)
    results = []
    for name, data in profiles.items():
        data["skills"] = list(data["skills"])
        results.append(data)
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    messages = []
    with open(args.input, 'r', encoding='utf-8') as fin:
        for line in fin:
            messages.append(json.loads(line))
    profiles = profile_students(messages)
    with open(args.output, 'w', encoding='utf-8') as fout:
        json.dump(profiles, fout, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
