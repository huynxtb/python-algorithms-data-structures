# Ternary Search

## Introduction
Ternary Search is a divide-and-conquer algorithm that is used to find the position of a target value within a sorted array. Unlike binary search, which divides the array into two halves, ternary search divides the array into three parts. This can be beneficial in certain scenarios where the search space is large and the cost of comparisons is high.

## Usage
Here is an example of how to use the `ternary_search` function:

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 5
result = ternary_search(arr, 0, len(arr) - 1, target)
print(f'Target found at index: {result}')  # Output: Target found at index: 4


## Detailed Explanation
The `ternary_search` function takes four parameters: a sorted list `arr`, the `left` index, the `right` index, and the `target` value. It calculates two midpoints, `mid1` and `mid2`, which divide the array into three segments. The function then checks if the target is equal to the values at these midpoints. If not, it determines which segment the target may lie in and recursively searches that segment. If the target is not found, the function returns -1.

## Complexity Analysis
- **Time Complexity:** O(log3(n)), where n is the number of elements in the array. This is because the search space is divided into three parts at each step.
- **Space Complexity:** O(log3(n)) due to the recursive stack space used by the function calls.