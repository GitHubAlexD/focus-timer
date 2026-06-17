#!/usr/bin/env python3
"""Pomodoro focus timer — 25 min work / 5 min break cycles."""

import time
import sys
import os
import signal

WORK_SECONDS = 25 * 60
BREAK_SECONDS = 5 * 60
BAR_WIDTH = 40

PHASES = [
    ("FOCUS", WORK_SECONDS, "🍅"),
    ("BREAK", BREAK_SECONDS, "☕"),
]

def beep(times=3):
    for _ in range(times):
        sys.stdout.write("\a")
        sys.stdout.flush()
        time.sleep(0.3)

def clear_line():
    sys.stdout.write("\r\033[K")
    sys.stdout.flush()

def render_bar(elapsed, total):
    filled = int(BAR_WIDTH * elapsed / total)
    bar = "█" * filled + "░" * (BAR_WIDTH - filled)
    remaining = total - elapsed
    mins, secs = divmod(remaining, 60)
    pct = int(100 * elapsed / total)
    return f"[{bar}] {mins:02d}:{secs:02d}  {pct:3d}%"

def run_phase(label, icon, duration):
    print(f"\n  {icon}  {label} — {duration // 60} minutes\n")
    start = time.time()
    try:
        while True:
            elapsed = int(time.time() - start)
            if elapsed >= duration:
                break
            bar = render_bar(elapsed, duration)
            sys.stdout.write(f"\r  {bar}")
            sys.stdout.flush()
            time.sleep(0.5)
    except KeyboardInterrupt:
        clear_line()
        print("\n  Interrupted. Goodbye!")
        sys.exit(0)
    clear_line()
    sys.stdout.write(f"\r  {render_bar(duration, duration)}")
    sys.stdout.flush()
    print()

def main():
    cycle = 1
    print("\n  ══════════════════════════════════════════")
    print("        POMODORO FOCUS TIMER")
    print("  ══════════════════════════════════════════")
    print("  Ctrl+C to stop at any time.\n")

    while True:
        print(f"  ─── Cycle {cycle} ───────────────────────────")
        for label, duration, icon in PHASES:
            run_phase(label, icon, duration)
            beep(2 if label == "FOCUS" else 1)
            if label == "FOCUS":
                print("  Done! Take a break.")
            else:
                print("  Break over. Back to work!")
        cycle += 1
        print()

if __name__ == "__main__":
    main()
