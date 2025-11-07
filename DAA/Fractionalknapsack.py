class Item:
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight
        self.ratio = value / weight

def fractional_knapsack(capacity, items):
    items.sort(key=lambda x: x.ratio, reverse=True)
    total_value, selected = 0, []

    for item in items:
        if capacity == 0:
            break

        if item.weight <= capacity:
            capacity -= item.weight
            total_value += item.value
            selected.append((item.value, item.weight, 1.0))
        else:
            fraction = capacity / item.weight
            total_value += item.value * fraction
            selected.append((item.value, item.weight, fraction))
            capacity = 0

    return total_value, selected

n = int(input("How many items? "))
items = []

for i in range(n):
    print(f"\nItem {i+1}:")
    value = float(input("Value: "))
    weight = float(input("Weight: "))
    items.append(Item(value, weight))

capacity = float(input("\nEnter knapsack capacity: "))

max_value, selected_items = fractional_knapsack(capacity, items)

print("\nSelected Items (value, weight, fraction):")
for val, wt, frac in selected_items:
    print(f"Value: {val}, Weight: {wt}, Fraction taken: {frac}")

print("\nTotal Maximum Value:", max_value)
