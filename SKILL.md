---
name: study-reminder
description: Study reminder assistant - schedule study sessions, send reminders, track completion status
---

# Study Reminder

Help students maintain study habits through scheduled reminders.

## Features
- Schedule daily/weekly study sessions
- Reminder notifications (console output)
- Track completion status
- Study streak tracking

## Input
- Subject to study
- Preferred study time
- Duration per session
- Frequency (daily/weekly)

## Output
- Reminder messages
- Completion tracking
- Streak statistics

## Constraints
- ❌ No mobile push notifications
- ❌ No calendar integration
- ❌ No complex scheduling algorithms

## Usage
```bash
python3 scripts/study-reminder.py add --subject "Math" --time "19:00" --duration 45 --frequency daily
python3 scripts/study-reminder.py list
python3 scripts/study-reminder.py check "Math"
```
