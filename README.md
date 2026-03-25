# Study Reminder - 学习提醒助手

定时提醒学习，追踪完成情况

## Quick Start

```bash
# 添加学习提醒
python3 scripts/study-reminder.py add --subject "数学" --time "19:00" --duration 45 --frequency daily

# 查看提醒列表
python3 scripts/study-reminder.py list

# 标记完成
python3 scripts/study-reminder.py check "数学"

# 查看统计
python3 scripts/study-reminder.py stats
```

## Commands
- `add` - Add study reminder
- `list` - List all reminders
- `check` - Mark as completed
- `stats` - Show completion statistics
