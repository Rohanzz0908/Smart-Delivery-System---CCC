# 🚚 Smart Delivery System — Algorithm Showcase

A compact, terminal-based Python project that demonstrates **five classic algorithm paradigms** through a cohesive real-world delivery & logistics theme.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Algorithms Implemented](#algorithms-implemented)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [How to Run](#how-to-run)
- [Sample Data](#sample-data)
- [Algorithm Details](#algorithm-details)
  - [1. Greedy — Delivery Scheduling](#1-greedy--delivery-scheduling)
  - [2. Dynamic Programming — Truck Loading (0/1 Knapsack)](#2-dynamic-programming--truck-loading-01-knapsack)
  - [3. Divide & Conquer — Merge Sort (Priority Sorting)](#3-divide--conquer--merge-sort-priority-sorting)
  - [4. Graph Algorithm — Dijkstra's Shortest Route](#4-graph-algorithm--dijkstras-shortest-route)
  - [5. Backtracking — Exact Weight Matching (Subset Sum)](#5-backtracking--exact-weight-matching-subset-sum)
- [Screenshots](#screenshots)
- [License](#license)

---

## Overview

The **Smart Delivery System** models a logistics company that needs to:
- Schedule deliveries within tight deadline slots
- Optimally load a weight-constrained truck
- Prioritize orders for dispatch sequencing
- Find the shortest route through a city delivery network
- Identify exact-weight order combinations for truck compartments

Each problem is solved using a different algorithmic paradigm, with **step-by-step execution traces**, **formatted tables**, and **visual output** rendered directly in the terminal.

---

## Algorithms Implemented

| # | Paradigm | Problem Solved | Complexity |
|---|----------|---------------|------------|
| 1 | **Greedy** | Schedule max deliveries within deadline slots | O(n²) |
| 2 | **Dynamic Programming** | 0/1 Knapsack — maximize truck load value | O(n × W) |
| 3 | **Divide & Conquer** | Merge Sort — sort orders by priority | O(n log n) |
| 4 | **Graph (Dijkstra's)** | Shortest delivery route through city network | O((V+E) log V) |
| 5 | **Backtracking** | Subset Sum — find exact weight combinations | O(2ⁿ) |

---

## Project Structure

```
algorithm-showcase/
├── main.py          # Single-file application containing all algorithms
└── README.md        # Project documentation (this file)
```

---

## Prerequisites

- **Python 3.6+** (uses f-strings and standard library only)
- No external dependencies — runs entirely on the Python standard library (`heapq`, `time`, `os`, `sys`, `io`)

---

## How to Run

1. **Clone or download** the project:
   ```bash
   git clone <repository-url>
   cd algorithm-showcase
   ```

2. **Run the application**:
   ```bash
   python main.py
   ```

3. **Navigate the menu** — choose an algorithm (1–5), run all at once (6), or exit (0):
   ```
   ╔══════════════════════════════════════════════════════════════╗
   ║         🚚  SMART DELIVERY SYSTEM  🚚                      ║
   ║         ─── Algorithm Showcase ───                          ║
   ╠══════════════════════════════════════════════════════════════╣
   ║   [1]  Greedy Algorithm                                      ║
   ║   [2]  Dynamic Programming (0/1 Knapsack)                    ║
   ║   [3]  Divide & Conquer (Merge Sort)                         ║
   ║   [4]  Graph Algorithm (Dijkstra's)                          ║
   ║   [5]  Backtracking (Subset Sum)                             ║
   ║   [6]  Run All Algorithms                                    ║
   ║   [0]  Exit                                                  ║
   ╚══════════════════════════════════════════════════════════════╝
   ```

> **Note (Windows):** The program automatically configures UTF-8 output for proper rendering of box-drawing characters and emoji.

---

## Sample Data

### Delivery Orders

The system uses **8 delivery orders**, each with weight, value, deadline, and priority:

| Order ID | Item | Weight (kg) | Value (₹) | Deadline (slot) | Priority |
|----------|------|:-----------:|:---------:|:---------------:|:--------:|
| ORD-101 | Electronics Kit | 4 | 120 | 3 | 8 |
| ORD-102 | Book Bundle | 2 | 40 | 1 | 5 |
| ORD-103 | Furniture Set | 8 | 200 | 5 | 9 |
| ORD-104 | Clothing Pack | 3 | 60 | 2 | 6 |
| ORD-105 | Kitchen Appliance | 5 | 150 | 4 | 7 |
| ORD-106 | Sports Gear | 6 | 90 | 2 | 4 |
| ORD-107 | Medicine Box | 1 | 80 | 1 | 10 |
| ORD-108 | Toy Collection | 3 | 50 | 3 | 3 |

### City Delivery Network

A weighted graph with 7 nodes representing the route from **Warehouse → Destination**:

```
            4           7
  Warehouse ───── Hub-A ───── Zone-1
      │    ╲     │  ╲         │  ╲
    8 │   3 ╲  6 │  3 ╲    2 │  5 ╲
      │      ╲   │    ╲     │    ╲
    Hub-B ──── Zone-2 ──── Zone-3   Destination
         4          3         6
```

---

## Algorithm Details

### 1. Greedy — Delivery Scheduling

**Problem:** Given a set of orders with values and deadline slots, schedule as many high-value deliveries as possible without missing deadlines.

**Approach:**
1. Sort orders by value (descending)
2. For each order, assign it to the latest available slot ≤ its deadline
3. Skip orders when no valid slot remains

**Key Output:** Schedule of dispatched orders, total value delivered, and missed orders.

---

### 2. Dynamic Programming — Truck Loading (0/1 Knapsack)

**Problem:** Given a truck with a capacity of **15 kg**, select orders to maximize total delivery value.

**Approach:**
1. Build a bottom-up DP table of dimensions `(n+1) × (W+1)`
2. For each item at each capacity, decide whether to include or exclude
3. Traceback through the table to identify selected items

**Key Output:** DP table (partial), selected items, capacity usage bar, and maximum value.

---

### 3. Divide & Conquer — Merge Sort (Priority Sorting)

**Problem:** Sort all delivery orders by priority for optimal dispatch sequencing.

**Approach:**
1. Recursively split the order list into halves
2. Sort each half independently
3. Merge sorted halves in descending priority order

**Key Output:** Step-by-step split/merge trace and the final sorted dispatch sequence.

---

### 4. Graph Algorithm — Dijkstra's Shortest Route

**Problem:** Find the shortest delivery route from **Warehouse** to **Destination** through a city network.

**Approach:**
1. Initialize distances (source = 0, rest = ∞)
2. Use a min-heap to greedily visit the nearest unvisited node
3. Relax edges and update shortest distances
4. Reconstruct the optimal path via predecessor tracking

**Key Output:** Step-by-step execution table, shortest distances to all nodes, and the optimal route with total distance.

---

### 5. Backtracking — Exact Weight Matching (Subset Sum)

**Problem:** Find all subsets of orders whose total weight equals exactly **12 kg** (a truck compartment limit).

**Approach:**
1. Explore the inclusion/exclusion decision tree for each order
2. Prune branches where the running weight exceeds the target
3. Collect all valid subsets and identify the best by value

**Key Output:** Nodes explored, branches pruned, all valid combinations, and the highest-value solution.

---

## Screenshots

After running the program, each algorithm displays:

- 📊 **Formatted tables** with input data and results
- 🔍 **Step-by-step traces** showing the algorithm's decision process
- 📈 **Visual indicators** (capacity bars, route diagrams, solution summaries)
- ✅❌ **Clear indicators** for included/excluded items

---

## License

This project is open-source and available for educational purposes.
