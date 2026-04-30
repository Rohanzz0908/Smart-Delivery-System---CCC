"""
BACKTRACKING — Exact Weight Matching (Subset Sum)

Finds all subsets of delivery orders whose total weight
exactly matches a truck compartment capacity, using
backtracking with pruning.
"""

from data import DELIVERY_ORDERS
from utils import print_header, print_subheader, print_table


def backtracking_subset_sum():
    print_header("BACKTRACKING — Exact Weight Matching (Subset Sum)")

    TARGET_WEIGHT = 12

    print(f"""
  ┌─────────────────────────────────────────────────────────┐
  │  PROBLEM: Find all subsets of orders whose total        │
  │  weight exactly equals {TARGET_WEIGHT} kg (truck compartment).     │
  │                                                         │
  │  APPROACH: Backtracking — explore inclusion/exclusion   │
  │  tree, prune when weight exceeds target.                │
  │                                                         │
  │  TIME COMPLEXITY: O(2^n)   SPACE: O(n)                 │
  └─────────────────────────────────────────────────────────┘""")

    orders = DELIVERY_ORDERS
    print_subheader("Available Orders")
    headers = ["Order ID", "Item", "Weight (kg)"]
    rows = [(o["id"], o["item"], o["weight"]) for o in orders]
    print_table(headers, rows)

    solutions = []
    nodes_explored = [0]
    pruned = [0]

    def backtrack(index, current_weight, current_subset):
        nodes_explored[0] += 1

        if current_weight == TARGET_WEIGHT:
            solutions.append(list(current_subset))
            # Don't return — there may be more solutions with weight-0 items (unlikely here)

        if index >= len(orders) or current_weight >= TARGET_WEIGHT:
            return

        # Include orders[index]
        next_weight = current_weight + orders[index]["weight"]
        if next_weight <= TARGET_WEIGHT:
            current_subset.append(orders[index])
            backtrack(index + 1, next_weight, current_subset)
            current_subset.pop()
        else:
            pruned[0] += 1  # Pruned this branch

        # Exclude orders[index]
        backtrack(index + 1, current_weight, current_subset)

    print_subheader(f"Searching for subsets with total weight = {TARGET_WEIGHT} kg...")
    backtrack(0, 0, [])

    print(f"\n  🔍 Nodes explored: {nodes_explored[0]}")
    print(f"  ✂️  Branches pruned: {pruned[0]}")
    print(f"  ✅ Solutions found: {len(solutions)}")

    if solutions:
        print_subheader("Valid Combinations")
        for i, subset in enumerate(solutions, 1):
            items = ", ".join(f"{o['id']}({o['weight']}kg)" for o in subset)
            total_val = sum(o["value"] for o in subset)
            print(f"  Solution {i}: [{items}]")
            print(f"             Weight: {sum(o['weight'] for o in subset)} kg | Value: ₹{total_val}")
            print()

        # Best solution by value
        best = max(solutions, key=lambda s: sum(o["value"] for o in s))
        print_subheader("Best Solution (by value)")
        headers = ["Order ID", "Item", "Weight (kg)", "Value (₹)"]
        rows = [(o["id"], o["item"], o["weight"], o["value"]) for o in best]
        print_table(headers, rows)
        print(f"  💰 Total value: ₹{sum(o['value'] for o in best)}")
    else:
        print("\n  ⚠️  No exact subset found for the target weight.")
