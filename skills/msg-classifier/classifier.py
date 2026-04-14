import json
import re
import argparse
import sys
import os

# 关键词和正则配置
INTENT_SIGNALS = {
    'question': [r'\?', r'？', r'怎么', r'为什么', r'请问', r'如何', r'在哪', r'吗'],
    'announcement': [r'@所有人', r'@全体成员', r'注意', r'截止', r'通知', r'deadline'],
    'submission': [r'\.zip', r'\.rar', r'\.7z', r'\.pdf', r'\.docx', r'C\d', r'作业', r'提交'],
    'resource': [r'http', r'https', r'分享', r'推荐', r'文档'],
    'social': [r'好的', r'谢谢', r'哈哈', r'收到', r'嗯', r'点赞', r'加油']
}

CHALLENGE_PATTERN = r'C([1-8])'

def classify_message(msg):
    content = msg.get('content', '')
    msg_type = msg.get('type', 'text')
    sender_nickname = msg.get('sender', {}).get('nickname', '')

    intent = 'discussion' 

    # Rule 1: Announcement (Teacher/Admin style)
    if any(re.search(p, content, re.I) for p in INTENT_SIGNALS['announcement']):
        intent = 'announcement'
    
    # Rule 2: Submission
    elif any(re.search(p, content, re.I) for p in INTENT_SIGNALS['submission']):
        intent = 'submission'
    
    # Rule 3: Question
    elif any(re.search(p, content, re.I) for p in INTENT_SIGNALS['question']):
        intent = 'question'
    
    # Rule 4: Resource
    elif any(re.search(p, content, re.I) for p in INTENT_SIGNALS['resource']):
        intent = 'resource'
    
    # Rule 5: Social
    elif any(re.search(p, content, re.I) for p in INTENT_SIGNALS['social']):
        intent = 'social'

    # Challenge Linker
    challenge_ref = None
    match = re.search(CHALLENGE_PATTERN, content, re.I)
    if match:
        challenge_ref = f"C{match.group(1)}"
    
    msg['intent'] = intent
    msg['challenge_ref'] = challenge_ref
    msg['confidence'] = 0.8
    
    return msg

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    processed_count = 0
    with open(args.input, 'r', encoding='utf-8') as fin, \
         open(args.output, 'w', encoding='utf-8') as fout:
        for line in fin:
            try:
                msg = json.loads(line)
                classified_msg = classify_message(msg)
                fout.write(json.dumps(classified_msg, ensure_ascii=False) + '\n')
                processed_count += 1
            except:
                pass

    print(f"Processed {processed_count} messages.")

if __name__ == '__main__':
    main()
