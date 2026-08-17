arr = [10, 25, 7, 45, 18]

smallest = arr[0]

for i in range(1, len(arr)):
    if arr[i] < smallest:
        smallest = arr[i]

print(smallest)