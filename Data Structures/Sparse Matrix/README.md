# Sparse Matrix

## Introduction

The `SparseMatrix` is a Python class designed for efficient storage and manipulation of matrices that contain a large proportion of zero elements. Traditional matrix representations store every element, which can be highly inefficient in terms of memory when most elements are zero. This implementation uses a dictionary to store only the non-zero elements and their corresponding indices, significantly reducing memory usage for sparse matrices.

It is particularly useful in fields like scientific computing, machine learning, and graph theory where matrices often exhibit sparsity.

## Usage


# Initialize a 5x5 sparse matrix
matrix_a = SparseMatrix(5, 5)

# Insert non-zero values
matrix_a.insert(0, 1, 10)
matrix_a.insert(2, 3, 25)
matrix_a.insert(4, 0, 5)
matrix_a.insert(1, 1, -7)

# Retrieve a value
print(f"Value at (0, 1): {matrix_a.get(0, 1)}")  # Output: Value at (0, 1): 10
print(f"Value at (1, 0): {matrix_a.get(1, 0)}")  # Output: Value at (1, 0): 0

# Get all non-zero elements and their indices
print(f"Non-zero elements: {matrix_a.get_non_zero_elements()}")
# Output: Non-zero elements: [(0, 1, 10), (2, 3, 25), (4, 0, 5), (1, 1, -7)]

# Initialize another sparse matrix for addition
matrix_b = SparseMatrix(5, 5)
matrix_b.insert(0, 1, 5)
matrix_b.insert(2, 3, -10)
matrix_b.insert(3, 3, 15)

# Perform matrix addition
matrix_c = matrix_a.add(matrix_b)

# Print the resulting sparse matrix (representation)
print(f"Matrix A: {matrix_a}")
print(f"Matrix B: {matrix_b}")
print(f"Matrix C (A + B): {matrix_c}")
# Output for Matrix C will show the combined non-zero elements.

# Example of inserting zero to remove an element
matrix_a.insert(0, 1, 0)
print(f"Non-zero elements after removing (0, 1): {matrix_a.get_non_zero_elements()}")


## Detailed Explanation

### Initialization (`__init__`)

- The constructor `__init__(self, rows, cols)` takes the number of rows and columns as arguments.
- It validates that `rows` and `cols` are positive integers.
- It initializes an empty dictionary `self.data` which will store the non-zero elements. The keys of this dictionary are tuples `(row, col)` representing the coordinates, and the values are the actual non-zero elements.

### Inserting a Value (`insert`)

- The `insert(self, row, col, value)` method adds or updates a value at a specific `(row, col)`.
- It first checks if the provided `row` and `col` are within the matrix bounds.
- If `value` is non-zero, it's added to or updated in the `self.data` dictionary.
- If `value` is zero and the `(row, col)` already exists in `self.data`, the entry is removed to maintain sparsity.

### Retrieving a Value (`get`)

- The `get(self, row, col)` method retrieves the value at a given `(row, col)`.
- It checks for valid indices.
- It uses the dictionary's `get()` method with a default value of `0`. This efficiently returns the stored value if it exists, or `0` if the `(row, col)` is not present in `self.data` (meaning it's a zero element).

### Getting Non-Zero Elements (`get_non_zero_elements`)

- The `get_non_zero_elements(self)` method returns a list of tuples. Each tuple contains `(row, col, value)` for all non-zero elements currently stored in the matrix.
- It simply converts the `self.data.items()` into a list.

### Matrix Addition (`add`)

- The `add(self, other)` method performs element-wise addition of the current sparse matrix with another `SparseMatrix` object (`other`).
- It first checks if `other` is a `SparseMatrix` instance and if both matrices have the same dimensions.
- A new `SparseMatrix` (`result`) is created with the same dimensions.
- The elements from `self` are copied to `result`.
- Then, for each non-zero element in `other`, its value is added to the corresponding element in `result`. If an element already exists in `result` (from `self`), their values are summed. If it doesn't exist, it's inserted.
- The `insert` method of `result` handles cases where the sum becomes zero, ensuring sparsity is maintained.

### String Representation (`__str__`, `__repr__`)

- `__str__` provides a human-readable string representation of the matrix, displaying it in a list-of-lists format, including zeros.
- `__repr__` provides a more developer-oriented representation, showing the object's class and its key attributes.

## Complexity Analysis

Let R be the number of rows, C be the number of columns, and N be the number of non-zero elements in the sparse matrix.

- **Initialization (`__init__`)**: 
  - Time: O(1)
  - Space: O(1) (for storing dimensions and the empty dictionary)

- **Insertion (`insert`)**: 
  - Time: O(1) on average (dictionary insertion/deletion). In the worst case (hash collisions), it can be O(N).
  - Space: O(1) (for adding/removing one element).

- **Retrieval (`get`)**: 
  - Time: O(1) on average (dictionary lookup). In the worst case (hash collisions), it can be O(N).
  - Space: O(1)

- **Get Non-Zero Elements (`get_non_zero_elements`)**: 
  - Time: O(N) (iterating through all non-zero elements).
  - Space: O(N) (to create the list of non-zero elements).

- **Matrix Addition (`add`)**: 
  - Time: O(N1 + N2), where N1 and N2 are the number of non-zero elements in the two matrices being added. This is because we iterate through the non-zero elements of both matrices and perform dictionary operations (average O(1)).
  - Space: O(N_result), where N_result is the number of non-zero elements in the resulting matrix. In the worst case, N_result can be up to N1 + N2.

**Overall Space Complexity**: The space complexity of the `SparseMatrix` is O(N), where N is the number of non-zero elements, which is significantly better than O(R * C) for dense matrices when N << R * C.
