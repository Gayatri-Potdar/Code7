def knapsack_01(weights, values, capacity):
    n = len(values)
    dp = [[0 for _ in range(capacity+1)] for _ in range(n+1)]

    # Build DP table
    for i in range(1, n+1):
        for w in range(1, capacity+1):
            if weights[i-1] <= w:
                include = values[i-1] + dp[i-1][w-weights[i-1]]
                exclude = dp[i-1][w]
                dp[i][w] = max(include, exclude)
            else:
                dp[i][w] = dp[i-1][w]

    # Track selected items
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(i-1)
            w -= weights[i-1]

    return dp[n][capacity], selected[::-1]

n = int(input("How many items? "))

weights = []
values = []

for i in range(n):
    print(f"\nItem {i+1}:")
    weights.append(int(input("Weight: ")))
    values.append(int(input("Value:  ")))

capacity = int(input("\nEnter knapsack capacity: "))

max_value, selected_items = knapsack_01(weights, values, capacity)

print("\n✅ Maximum Value:", max_value)
print("✅ Selected item indices:", selected_items)

print("\n✅ Selected Items:")
for idx in selected_items:
    print(f"Item {idx} -> Weight: {weights[idx]}, Value: {values[idx]}")
