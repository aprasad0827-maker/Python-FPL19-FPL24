
import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")
print("Elements at indices 1, 3, 5, ...:", arr[1::2])
print("After adding 5:", arr + 5)
