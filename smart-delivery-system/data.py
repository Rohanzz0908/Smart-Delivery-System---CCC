"""
Sample data for the Smart Delivery System.
Contains delivery orders and city delivery network graph.
"""

DELIVERY_ORDERS = [
    {"id": "ORD-101", "item": "Electronics Kit",  "weight": 4,  "value": 120, "deadline": 3, "priority": 8},
    {"id": "ORD-102", "item": "Book Bundle",      "weight": 2,  "value": 40,  "deadline": 1, "priority": 5},
    {"id": "ORD-103", "item": "Furniture Set",     "weight": 8,  "value": 200, "deadline": 5, "priority": 9},
    {"id": "ORD-104", "item": "Clothing Pack",     "weight": 3,  "value": 60,  "deadline": 2, "priority": 6},
    {"id": "ORD-105", "item": "Kitchen Appliance", "weight": 5,  "value": 150, "deadline": 4, "priority": 7},
    {"id": "ORD-106", "item": "Sports Gear",       "weight": 6,  "value": 90,  "deadline": 2, "priority": 4},
    {"id": "ORD-107", "item": "Medicine Box",      "weight": 1,  "value": 80,  "deadline": 1, "priority": 10},
    {"id": "ORD-108", "item": "Toy Collection",    "weight": 3,  "value": 50,  "deadline": 3, "priority": 3},
]

# City delivery graph: city -> [(neighbor, distance_km)]
CITY_GRAPH = {
    "Warehouse":   [("Hub-A", 4), ("Hub-B", 8)],
    "Hub-A":       [("Warehouse", 4), ("Hub-B", 3), ("Zone-1", 7), ("Zone-2", 6)],
    "Hub-B":       [("Warehouse", 8), ("Hub-A", 3), ("Zone-2", 4), ("Zone-3", 5)],
    "Zone-1":      [("Hub-A", 7), ("Zone-2", 2), ("Destination", 5)],
    "Zone-2":      [("Hub-A", 6), ("Hub-B", 4), ("Zone-1", 2), ("Zone-3", 3), ("Destination", 8)],
    "Zone-3":      [("Hub-B", 5), ("Zone-2", 3), ("Destination", 6)],
    "Destination": [("Zone-1", 5), ("Zone-2", 8), ("Zone-3", 6)],
}
