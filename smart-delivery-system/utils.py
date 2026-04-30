"""
Utility functions for terminal display — headers, tables, screen control.
"""

import os
import sys
import time


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def pause():
    input("\n  Press Enter to continue...")


def print_header(title):
    width = 60
    print(f"\n  {'═' * width}")
    print(f"  ║ {title:^{width - 4}} ║")
    print(f"  {'═' * width}")


def print_subheader(text):
    print(f"\n  ── {text} {'─' * (50 - len(text))}")


def print_table(headers, rows, col_widths=None):
    """Print a formatted table with box-drawing characters."""
    if col_widths is None:
        col_widths = [max(len(str(h)), max((len(str(r[i])) for r in rows), default=0)) + 2
                      for i, h in enumerate(headers)]

    header_line = "  │ " + " │ ".join(f"{h:<{col_widths[i]}}" for i, h in enumerate(headers)) + " │"
    sep_line = "  ├─" + "─┼─".join("─" * w for w in col_widths) + "─┤"
    top_line = "  ┌─" + "─┬─".join("─" * w for w in col_widths) + "─┐"
    bot_line = "  └─" + "─┴─".join("─" * w for w in col_widths) + "─┘"

    print(top_line)
    print(header_line)
    print(sep_line)
    for row in rows:
        print("  │ " + " │ ".join(f"{str(row[i]):<{col_widths[i]}}" for i in range(len(headers))) + " │")
    print(bot_line)


def animate_text(text, delay=0.01):
    """Print text character by character for a typewriter effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
