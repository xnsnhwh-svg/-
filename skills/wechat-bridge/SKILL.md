# Skill: WeChat Bridge

## Description
Extracts raw message stream from local WeChat backups (Excel/DB) and standardizes them into JSON Lines format.

## Trigger Words
- `wechat-bridge`
- `extract messages`

## Input
- `excel_path`: Path to the WeChat backup Excel file.
- `days`: Number of days of messages to extract.

## Output
- `messages.jsonl`: Standardized JSON Lines message stream.
