#!/usr/bin/env python3
"""Study Reminder - Study session scheduler and reminder"""

import argparse
import json
import os
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path.home() / ".study-reminder"
REMINDERS_FILE = DATA_DIR / "reminders.json"
COMPLETION_FILE = DATA_DIR / "completion.json"

def init_data():
    """Initialize data directory"""
    DATA_DIR.mkdir(exist_ok=True)
    if not REMINDERS_FILE.exists():
        with open(REMINDERS_FILE, 'w') as f:
            json.dump([], f)
    if not COMPLETION_FILE.exists():
        with open(COMPLETION_FILE, 'w') as f:
            json.dump({}, f)

def load_reminders():
    """Load all reminders"""
    init_data()
    with open(REMINDERS_FILE, 'r') as f:
        return json.load(f)

def save_reminders(reminders):
    """Save reminders"""
    with open(REMINDERS_FILE, 'w') as f:
        json.dump(reminders, f, indent=2)

def load_completion():
    """Load completion records"""
    init_data()
    with open(COMPLETION_FILE, 'r') as f:
        return json.load(f)

def save_completion(completion):
    """Save completion records"""
    with open(COMPLETION_FILE, 'w') as f:
        json.dump(completion, f, indent=2)

def cmd_add(subject, time, duration, frequency):
    """Add study reminder"""
    reminders = load_reminders()
    
    reminder = {
        "id": len(reminders) + 1,
        "subject": subject,
        "time": time,
        "duration": duration,
        "frequency": frequency,
        "created_at": datetime.now().isoformat(),
        "active": True
    }
    
    reminders.append(reminder)
    save_reminders(reminders)
    
    print(f"✅ 已添加学习提醒")
    print(f"   科目: {subject}")
    print(f"   时间: {time}")
    print(f"   时长: {duration}分钟")
    print(f"   频率: {frequency}")
    print(f"\n💡 提醒: 使用 'list' 查看所有提醒")

def cmd_list():
    """List all reminders"""
    reminders = load_reminders()
    
    if not reminders:
        print("📭 暂无学习提醒")
        return
    
    print("=" * 60)
    print("📚 学习提醒列表")
    print("=" * 60)
    
    for r in reminders:
        status = "✅" if r.get('active') else "⏸️"
        print(f"\n{status} [{r['id']}] {r['subject']}")
        print(f"   时间: {r['time']} | 时长: {r['duration']}分钟 | 频率: {r['frequency']}")
    
    print("\n" + "-" * 60)
    print(f"   共 {len(reminders)} 个提醒")

def cmd_check(subject):
    """Mark study as completed"""
    completion = load_completion()
    today = datetime.now().strftime("%Y-%m-%d")
    
    if subject not in completion:
        completion[subject] = []
    
    completion[subject].append({
        "date": today,
        "timestamp": datetime.now().isoformat()
    })
    
    save_completion(completion)
    
    # Calculate streak
    streak = calculate_streak(completion.get(subject, []))
    
    print(f"✅ 已完成: {subject}")
    print(f"   日期: {today}")
    print(f"   🔥 连续打卡: {streak}天")

def calculate_streak(records):
    """Calculate streak from records"""
    if not records:
        return 0
    
    dates = sorted(set(r['date'] for r in records), reverse=True)
    
    streak = 0
    today = datetime.now().date()
    
    for date_str in dates:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()
        if (today - date).days == streak:
            streak += 1
        else:
            break
    
    return streak

def cmd_stats():
    """Show completion statistics"""
    completion = load_completion()
    reminders = load_reminders()
    
    if not completion:
        print("📭 暂无完成记录")
        return
    
    print("=" * 60)
    print("📊 学习统计")
    print("=" * 60)
    
    total_completions = sum(len(records) for records in completion.values())
    
    print(f"\n💯 总完成次数: {total_completions}")
    
    print(f"\n📈 各科统计:")
    print("-" * 60)
    
    for subject, records in completion.items():
        streak = calculate_streak(records)
        unique_days = len(set(r['date'] for r in records))
        print(f"   {subject:15} | 完成{unique_days}天 | 🔥{streak}天 streak")
    
    # Today's reminder
    print(f"\n⏰ 今日提醒:")
    print("-" * 60)
    today = datetime.now()
    has_reminder = False
    
    for r in reminders:
        if r.get('active'):
            # Simple check: if reminder exists, show it
            print(f"   📚 {r['subject']} - {r['time']} ({r['duration']}分钟)")
            has_reminder = True
    
    if not has_reminder:
        print("   今日无提醒")

def cmd_remind():
    """Show today's reminders"""
    reminders = load_reminders()
    completion = load_completion()
    
    if not reminders:
        print("📭 暂无学习提醒")
        return
    
    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M")
    
    print("=" * 60)
    print(f"⏰ 学习提醒 - 现在 {current_time}")
    print("=" * 60)
    
    for r in reminders:
        if not r.get('active'):
            continue
        
        # Check if already completed today
        subject_completion = completion.get(r['subject'], [])
        completed_today = any(c['date'] == today for c in subject_completion)
        
        if completed_today:
            status = "✅ 已完成"
        else:
            status = "⏳ 待完成"
        
        print(f"\n   📚 {r['subject']}")
        print(f"      时间: {r['time']} | 时长: {r['duration']}分钟 | {status}")

def main():
    parser = argparse.ArgumentParser(description="Study Reminder")
    subparsers = parser.add_subparsers(dest='command')
    
    # add
    add_parser = subparsers.add_parser('add', help='Add reminder')
    add_parser.add_argument('--subject', required=True)
    add_parser.add_argument('--time', required=True)
    add_parser.add_argument('--duration', type=int, required=True)
    add_parser.add_argument('--frequency', choices=['daily', 'weekly'], required=True)
    
    # list
    subparsers.add_parser('list', help='List reminders')
    
    # check
    check_parser = subparsers.add_parser('check', help='Mark as completed')
    check_parser.add_argument('subject')
    
    # stats
    subparsers.add_parser('stats', help='Show statistics')
    
    # remind
    subparsers.add_parser('remind', help='Show today\'s reminders')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        cmd_add(args.subject, args.time, args.duration, args.frequency)
    elif args.command == 'list':
        cmd_list()
    elif args.command == 'check':
        cmd_check(args.subject)
    elif args.command == 'stats':
        cmd_stats()
    elif args.command == 'remind':
        cmd_remind()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
