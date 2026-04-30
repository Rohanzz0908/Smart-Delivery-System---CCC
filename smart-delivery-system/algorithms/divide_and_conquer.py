"""
DIVIDE & CONQUER — Merge Sort (Priority Sorting)

Sorts delivery orders by priority using merge sort,
showing the recursive split-merge process step by step.
"""

from data import DELIVERY_ORDERS
from utils import print_header, print_subheader, print_table


def divide_and_conquer_sort():
    print_header("DIVIDE & CONQUER — Merge Sort (Priority Sorting)")

    print("""
  ┌─────────────────────────────────────────────────────────┐
  │  PROBLEM: Sort delivery orders by priority for          │
  │  dispatch sequencing.                                   │
  │                                                         │
  │  APPROACH: Merge Sort — recursively divide, sort,       │
  │  and merge sublists.                                    │
  │                                                         │
  │  TIME COMPLEXITY: O(n log n)   SPACE: O(n)             │
  └─────────────────────────────────────────────────────────┘""")

    orders = [{"id": o["id"], "item": o["item"], "priority": o["priority"]} for o in DELIVERY_ORDERS]

    print_subheader("Unsorted Orders")
    headers = ["Order ID", "Item", "Priority"]
    rows = [(o["id"], o["item"], o["priority"]) for o in orders]
    print_table(headers, rows)

    step_log = []

    def merge_sort(arr, depth=0):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        indent = "    " * depth
        step_log.append(f"{indent}Split: [{', '.join(o['id'] for o in arr)}]")
        step_log.append(f"{indent}  Left:  [{', '.join(o['id'] for o in left)}]")
        step_log.append(f"{indent}  Right: [{', '.join(o['id'] for o in right)}]")

        left = merge_sort(left, depth + 1)
        right = merge_sort(right, depth + 1)

        merged = merge(left, right)
        step_log.append(f"{indent}Merged: [{', '.join(o['id'] for o in merged)}]")
        return merged

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i]["priority"] >= right[j]["priority"]:  # Descending
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    sorted_orders = merge_sort(orders)

    print_subheader("Merge Sort Steps (Divide → Conquer → Combine)")
    for step in step_log:
        print(f"  {step}")

    print_subheader("Sorted Orders (by Priority — Descending)")
    headers = ["Dispatch #", "Order ID", "Item", "Priority"]
    rows = [(i + 1, o["id"], o["item"], o["priority"]) for i, o in enumerate(sorted_orders)]
    print_table(headers, rows)
