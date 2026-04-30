"""
DYNAMIC PROGRAMMING — Truck Loading (0/1 Knapsack)

Optimally loads a truck with limited capacity to maximize
total delivery value using bottom-up dynamic programming.
"""

from data import DELIVERY_ORDERS
from utils import print_header, print_subheader, print_table


def dp_knapsack():
    print_header("DYNAMIC PROGRAMMING — Truck Loading (0/1 Knapsack)")

    TRUCK_CAPACITY = 15  # kg

    print(f"""
  ┌─────────────────────────────────────────────────────────┐
  │  PROBLEM: Load truck (capacity {TRUCK_CAPACITY} kg) to maximize   │
  │  total delivery value.                                  │
  │                                                         │
  │  APPROACH: 0/1 Knapsack via bottom-up DP table.         │
  │                                                         │
  │  TIME COMPLEXITY: O(n × W)   SPACE: O(n × W)           │
  └─────────────────────────────────────────────────────────┘""")

    orders = DELIVERY_ORDERS
    n = len(orders)
    W = TRUCK_CAPACITY

    # Show available orders
    print_subheader("Available Orders")
    headers = ["Order ID", "Item", "Weight (kg)", "Value (₹)"]
    rows = [(o["id"], o["item"], o["weight"], o["value"]) for o in orders]
    print_table(headers, rows)

    # Build DP table
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = orders[i - 1]["weight"]
        val = orders[i - 1]["value"]
        for w in range(W + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - wt] + val)
            else:
                dp[i][w] = dp[i - 1][w]

    # Traceback to find selected items
    selected = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(orders[i - 1])
            w -= orders[i - 1]["weight"]

    selected.reverse()

    # Show DP table (partial — last few rows & columns for readability)
    print_subheader("DP Table (last 4 items × capacities 0–15)")
    cap_headers = ["Item \\ Cap"] + [str(c) for c in range(W + 1)]
    dp_rows = []
    for i in range(max(0, n - 3), n + 1):
        label = orders[i - 1]["id"] if i > 0 else "Base"
        dp_rows.append([label] + dp[i])
    print_table(cap_headers, dp_rows, col_widths=[10] + [4] * (W + 1))

    print_subheader("Optimal Loading")
    total_weight = sum(o["weight"] for o in selected)
    total_value = dp[n][W]

    headers = ["Order ID", "Item", "Weight (kg)", "Value (₹)"]
    rows = [(o["id"], o["item"], o["weight"], o["value"]) for o in selected]
    print_table(headers, rows)

    bar_filled = int((total_weight / W) * 30)
    bar_empty = 30 - bar_filled
    print(f"\n  Truck: [{'█' * bar_filled}{'░' * bar_empty}] {total_weight}/{W} kg")
    print(f"  💰 Maximum value: ₹{total_value}")
