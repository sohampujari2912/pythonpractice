a = [10, 20, 30, 40, 50, 60]
key = 40

low = 0
high = len(a) - 1

while low <= high:
    mid = (low + high) // 2

    if a[mid] == key:
        print("Found at index", mid)
        break
    elif a[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Not Found")