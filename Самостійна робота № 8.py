arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

best_sum = arr[0]
best_start = 0
best_end = 0
current_sum = arr[0]
current_start = 0

for i in range(1, len(arr)):
    if current_sum < 0:
        current_sum = arr[i]
        current_start = i
    else:
        current_sum += arr[i]
    if current_sum > best_sum:
        best_sum = current_sum
        best_start = current_start
        best_end = i

print(f"Максимальна сума підмасиву {arr[best_start:best_end + 1]}: {best_sum}")


