#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

make.fun entry: writes one line (1-180 chars) to /output/entry.txt.
"""
import os

# The punchline: the excuse isn't traffic or an alarm — the two machines
# the worker depends on unionised against them, so the "negotiation"
# is what actually made them miss standup.
LINE = "I was on my way when my coffee machine and my laptop formed a union and went on strike, and I had to negotiate."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
