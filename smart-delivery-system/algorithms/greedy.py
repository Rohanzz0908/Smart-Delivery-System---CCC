"""
GREEDY ALGORITHM — Delivery Scheduling (Job Scheduling by Deadline)

Schedules the maximum number of high-value deliveries within
their respective deadline slots using a greedy approach.
"""

from data import DELIVERY_ORDERS
from utils import print_header, print_subheader, print_table


def greedy_job_scheduling():
    print_header("GREEDY ALGORITHM — Delivery Scheduling")

    print("""
  ┌─────────────────────────────────────────────────────────┐
  │  PROBLEM: Schedule maximum deliveries within deadlines  │
  │                                                         │
  │  APPROACH: Greedy — always pick the highest-value       │
  │  order that can still meet its deadline slot.           │
  │                                                         │
  │  TIME COMPLEXITY: O(n²)   SPACE: O(n)                  │
  └─────────────────────────────────────────────────────────┘""")

    orders = sorted(DELIVERY_ORDERS, key=lambda x: x["value"], reverse=True)
    max_deadline = max(o["deadline"] for o in orders)

    # Show all orders sorted by value
    print_subheader("Orders sorted by value (descending)")
    headers = ["Order ID", "Item", "Value (₹)", "Deadline (slot)"]
    rows = [(o["id"], o["item"], o["value"], o["deadline"]) for o in orders]
    print_table(headers, rows)

    # Greedy scheduling
    slots = [None] * (max_deadline + 1)  # 1-indexed
    scheduled = []
    skipped = []

    print_subheader("Greedy Selection Process")
    for order in orders:
        placed = False
        # Try to place in latest available slot <= deadline
        for slot in range(order["deadline"], 0, -1):
            if slots[slot] is None:
                slots[slot] = order
                scheduled.append((slot, order))
                print(f"  ✅ Slot {slot}: {order['id']} ({order['item']}) — Value ₹{order['value']}")
                placed = True
                break
        if not placed:
            skipped.append(order)
            print(f"  ❌ Skipped: {order['id']} ({order['item']}) — No slot available before deadline {order['deadline']}")

    total_value = sum(o["value"] for _, o in scheduled)

    print_subheader("Result")
    print(f"  📦 Scheduled {len(scheduled)} / {len(orders)} orders")
    print(f"  💰 Total value delivered: ₹{total_value}")
    print(f"  🚫 Missed orders: {len(skipped)}")

    print_subheader("Final Schedule")
    headers = ["Slot", "Order ID", "Item", "Value (₹)"]
    rows = [(s, o["id"], o["item"], o["value"]) for s, o in sorted(scheduled)]
    print_table(headers, rows)
