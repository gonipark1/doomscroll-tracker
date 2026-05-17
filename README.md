# DoomScroll Tracker

A simple Python script that notifies you when you've been on social media for too long.

## How it works

- Checks your active window name every 2 seconds
- Sends a Windows notification after every 20 consecutive minutes of doomscrolling
- Resets if you've been away from social media for 30 minutes

## Install

```
pip install pywin32 psutil winotify
```

## Settings

At the top of the script you can change:

- `SOCIAL_MEDIA_KEYWORDS` — which sites/apps names to track
- `NOTIFY_EVERY` — how often to notify (default: 20 min)
- `RESET_AFTER` — how long away before the timer resets (default: 30 min)
