import json
import argparse
import sys
import os

def extract_qa(messages):
    questions = {}
    qa_pairs = []
    for msg in messages:
        msg_id = msg.get('msgid')
        intent = msg.get('intent')
        content = msg.get('content')
        timestamp = msg.get('timestamp')
        reply_to = msg.get('reply_to')
        if intent == 'question':
            questions[msg_id] = {"question": content, "timestamp": timestamp, "msg_id": msg_id}
        elif intent == 'answer' and reply_to:
            if reply_to in questions:
                q = questions[reply_to]
                qa_pairs.append({"question": q["question"], "answer": content, "timestamp": timestamp})
    return qa_pairs

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    messages = []
    with open(args.input, 'r', encoding='utf-8') as fin:
        for line in fin:
            messages.append(json.loads(line))
    qa_pairs = extract_qa(messages)
    with open(args.output, 'w', encoding='utf-8') as fout:
        json.dump(qa_pairs, fout, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
