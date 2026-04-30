"""
╔══════════════════════════════════════════════════════════════╗
║            SMART DELIVERY SYSTEM - Algorithm Showcase        ║
║  Demonstrates: Greedy, DP, Divide & Conquer, Graph,         ║
║                Backtracking algorithms                       ║
╚══════════════════════════════════════════════════════════════╝

A terminal-based Python project that solves real delivery/logistics
problems using five classic algorithm paradigms.

Run: python main.py
"""

import sys
import os
import io
import time

# Force UTF-8 output on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stdin.encoding != 'utf-8':
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')

# Add project root to path so algorithm modules can import data & utils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils import clear_screen, pause
from algorithms.greedy import greedy_job_scheduling
from algorithms.dynamic_programming import dp_knapsack
from algorithms.divide_and_conquer import divide_and_conquer_sort
from algorithms.graph import dijkstra_shortest_path
from algorithms.backtracking import backtracking_subset_sum


def show_main_menu():
    clear_screen()
    print("""
  ╔══════════════════════════════════════════════════════════════╗
  ║         🚚  SMART DELIVERY SYSTEM  🚚                      ║
  ║         ─── Algorithm Showcase ───                          ║
  ╠══════════════════════════════════════════════════════════════╣
  ║                                                              ║
  ║   [1]  Greedy Algorithm                                      ║
  ║        → Schedule max deliveries within deadline slots       ║
  ║                                                              ║
  ║   [2]  Dynamic Programming (0/1 Knapsack)                    ║
  ║        → Optimally load truck to maximize delivery value     ║
  ║                                                              ║
  ║   [3]  Divide & Conquer (Merge Sort)                         ║
  ║        → Sort orders by priority for dispatch                ║
  ║                                                              ║
  ║   [4]  Graph Algorithm (Dijkstra's)                          ║
  ║        → Find shortest delivery route through city           ║
  ║                                                              ║
  ║   [5]  Backtracking (Subset Sum)                             ║
  ║        → Find orders matching exact truck compartment weight ║
  ║                                                              ║
  ║   [6]  Run All Algorithms                                    ║
  ║                                                              ║
  ║   [0]  Exit                                                  ║
  ║                                                              ║
  ╚══════════════════════════════════════════════════════════════╝
    """)


def run_all():
    algorithms = [
        greedy_job_scheduling,
        dp_knapsack,
        divide_and_conquer_sort,
        dijkstra_shortest_path,
        backtracking_subset_sum,
    ]
    for algo in algorithms:
        algo()
        print("\n" + "  " + "▬" * 60)
        pause()


def main():
    menu_actions = {
        "1": greedy_job_scheduling,
        "2": dp_knapsack,
        "3": divide_and_conquer_sort,
        "4": dijkstra_shortest_path,
        "5": backtracking_subset_sum,
        "6": run_all,
    }

    while True:
        show_main_menu()
        choice = input("  Enter your choice (0-6): ").strip()

        if choice == "0":
            print("\n  👋 Thank you for using Smart Delivery System!")
            print("  Goodbye!\n")
            break
        elif choice in menu_actions:
            clear_screen()
            menu_actions[choice]()
            pause()
        else:
            print("  ⚠️  Invalid choice. Please try again.")
            time.sleep(1)


if __name__ == "__main__":
    main()
