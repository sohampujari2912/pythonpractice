partitions = 0
comparisons = 0

def merge_sort(arr):
    global partitions, comparisons

    if len(arr) <= 1:
        return arr

   
    # Count partitions
    partitions += 1

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        # Count comparisons
        comparisons += 1

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


arr = [28, 17, 44, 5, 10, 81, 11]

sorted_arr = merge_sort(arr)

print("Original Array:", arr)
print("Sorted Array:", sorted_arr)
print("Number of Partitions:", partitions)
print("Number of Comparisons:", comparisons)