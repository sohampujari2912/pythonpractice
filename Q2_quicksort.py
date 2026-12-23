partitions = 0
swaps = 0

def quick_sort(arr):
    global partitions, swaps

    if len(arr) <= 1:
        return arr

    # Count partitions
    partitions += 1

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    # Count swaps (elements moved to left/right partitions)
    swaps += len(arr) - 1

    return quick_sort(left) + [pivot] + quick_sort(right)


# Accept array elements from user
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original array:", arr)

sorted_arr = quick_sort(arr)

print("Sorted array:", sorted_arr)
print("Number of Partitions:", partitions)
print("Number of Swaps:", swaps)