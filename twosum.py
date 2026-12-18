def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # Stores {number: index}

    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
            
        seen[num] = i
        
    return []  # Return empty list if no solution exists

# Example usage:
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1]
