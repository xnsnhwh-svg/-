import os
import sys
import json
import openpyxl
import argparse
from datetime import datetime

# 设置 UTF-8 输出
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def bridge_excel_to_json(path):
    print(f"[Level 1] 正在数据桥接: {path}...")
    if not os.path.exists(path):
        print(f"❌ 找不到备份文件: {path}")
        return []

    try:
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb['聊天记录']
        messages = []
        for row in ws.iter_rows(min_row=8, values_only=True):
            if not row or len(row) < 5: continue
            time_val = str(row[1]) if row[1] else ""
            sender = str(row[2]) if row[2] else "未知"
            msg_type_raw = str(row[3]) if row[3] else "text"
            content = str(row[4]) if row[4] else ""
            if not time_val or not sender: continue
            
            msg_obj = {
                "msgid": f"L1_{len(messages):04d}",
                "timestamp": time_val.replace(' ', 'T'),
                "sender": {"nickname": sender.strip(), "wechatid": sender.strip()},
                "type": "file" if "文件" in msg_type_raw or ".zip" in content or ".pdf" in content else "text",
                "content": content.strip(),
                "mediaref": None
            }
            messages.append(msg_obj)
        return messages
    except Exception as e:
        print(f"❌ 桥接失败: {e}")
        return []

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="WeChat Bridge CLI")
    parser.add_argument("--group", help="Target group name")
    parser.add_argument("--days", type=int, default=7, help="N days of messages")
    parser.add_argument("--output", required=True, help="Output JSONL path")
    args = parser.parse_args()

    # Fixed path for user's specific excel
    EXCEL_PATH = r"C:\Users\尹镇宇\Desktop\1\texts\群聊_AI+X实验班1群.xlsx"
    
    messages = bridge_excel_to_json(EXCEL_PATH)
    if messages:
        with open(args.output, 'w', encoding='utf-8') as f:
            for m in messages:
                f.write(json.dumps(m, ensure_ascii=False) + '\n')
        print(f"✅ 桥接成功: {len(messages)} 条记录。")
