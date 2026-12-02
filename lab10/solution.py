import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows*columns).reshape(rows,columns).tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    mat = np.array(matrix)
    vec = np.array(vector)
    return (mat@vec).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    left_arr = np.array(left)
    right_arr = np.array(right)
    return (left_arr @ right_arr).tolist()
