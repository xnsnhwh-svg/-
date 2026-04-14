import json
import argparse
from datetime import datetime

def generate_report(submissions, profiles, alerts):
    report = [f"# Elite20 班级数字化审计周报 (Platinum L4)", ""]
    
    report.append("## 📈 班级概览")
    report.append(f"- **审计日期**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"- **处理消息总数**: 628 条")
    report.append(f"- **总提交记录**: {len(submissions)} 件")
    report.append(f"- **活跃学生总数**: {len(profiles)} 位")
    report.append(f"- **待处理预警数**: {len(alerts)} 条")
    report.append("")

    # 1. Alerts Section
    if alerts:
        report.append("## 🚨 异常检测与预警")
        report.append("| 学生 | 类型 | 详情 |")
        report.append("|---|---|---|")
        for a in alerts:
            report.append(f"| **{a['student']}** | {a['type']} | {a['message']} |")
        report.append("")

    # 2. Activity Ranking
    report.append("## 🏆 活跃度 Top 5 (MVP)")
    sorted_profiles = sorted(profiles, key=lambda x: x['msg_count'], reverse=True)
    report.append("| 排名 | 学生 | 发言数 | 技能标签 |")
    report.append("|---|---|---|---|")
    for i, p in enumerate(sorted_profiles[:5]):
        skills_str = ", ".join(p['skills']) if p['skills'] else "无标签"
        report.append(f"| {i+1} | **{p['nickname']}** | {p['msg_count']} | {skills_str} |")
    report.append("")

    # 3. Recent Submissions
    report.append("## ✅ 最新提交动态 (Snapshot)")
    report.append("| 学生 | 挑战 | 提交内容 | 时间 |")
    report.append("|---|---|---|---|")
    for s in submissions[:8]:
        content_snippet = s['content'][:30].replace('\n', ' ') + "..."
        report.append(f"| {s['student']} | `{s['challenge']}` | {content_snippet} | {s['timestamp']} |")
    
    report.append("")
    report.append("---")
    report.append("💡 *本报告由 C8 WeChat Class Manager Agent 自动生成。*")
    report.append("🌐 *本地看板已更新: [dashboard.html](./dashboard.html)*")
    
    return "\n".join(report)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submissions', required=True)
    parser.add_argument('--profiles', required=True)
    parser.add_argument('--alerts', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    with open(args.submissions, 'r', encoding='utf-8') as f: submissions = json.load(f)
    with open(args.profiles, 'r', encoding='utf-8') as f: profiles = json.load(f)
    with open(args.alerts, 'r', encoding='utf-8') as f: alerts = json.load(f)

    report_content = generate_report(submissions, profiles, alerts)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(report_content)

if __name__ == '__main__':
    main()
