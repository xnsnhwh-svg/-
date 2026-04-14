import json
import argparse
import os

def track_submissions(messages):
    submissions = []
    for msg in messages:
        if msg.get('intent') == 'submission' and msg.get('challenge_ref'):
            submissions.append({
                "student": msg.get('sender', {}).get('nickname', 'Unknown'),
                "challenge": msg.get('challenge_ref'),
                "timestamp": msg.get('timestamp'),
                "content": msg.get('content'),
                "status": "received"
            })
    return submissions

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    messages = []
    with open(args.input, 'r', encoding='utf-8') as fin:
        for line in fin:
            messages.append(json.loads(line))

    submissions = track_submissions(messages)
    with open(args.output, 'w', encoding='utf-8') as fout:
        json.dump(submissions, fout, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
