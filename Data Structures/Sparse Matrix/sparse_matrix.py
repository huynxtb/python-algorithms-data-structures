class SparseMatrix:
    def __init__(self, rows, cols):
        if not isinstance(rows, int) or not isinstance(cols, int) or rows <= 0 or cols <= 0:
            raise ValueError("Matrix dimensions must be positive integers.")
        self.rows = rows
        self.cols = cols
        self.data = {}  # Stores non-zero elements as {(row, col): value}

    def insert(self, row, col, value):
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise IndexError("Matrix index out of bounds.")
        if value != 0:
            self.data[(row, col)] = value
        elif (row, col) in self.data:
            del self.data[(row, col)]

    def get(self, row, col):
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise IndexError("Matrix index out of bounds.")
        return self.data.get((row, col), 0)

    def get_non_zero_elements(self):
        return list(self.data.items())

    def add(self, other):
        if not isinstance(other, SparseMatrix):
            raise TypeError("Can only add SparseMatrix to SparseMatrix.")
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions for addition.")

        result = SparseMatrix(self.rows, self.cols)

        # Add elements from self
        for (row, col), value in self.data.items():
            result.insert(row, col, value)

        # Add elements from other
        for (row, col), value in other.data.items():
            current_value = result.get(row, col)
            result.insert(row, col, current_value + value)

        return result

    def __str__(self):
        matrix_str = "["
        for r in range(self.rows):
            row_str = "["
            for c in range(self.cols):
                row_str += str(self.get(r, c))
                if c < self.cols - 1:
                    row_str += ", "
            row_str += "]"
            matrix_str += row_str
            if r < self.rows - 1:
                matrix_str += ", "
        matrix_str += "]"
        return matrix_str

    def __repr__(self):
        return f"SparseMatrix(rows={self.rows}, cols={self.cols}, data={self.data})"