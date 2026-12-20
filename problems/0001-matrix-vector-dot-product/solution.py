def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    result = []
    len_b = len(b)

    for vector in a:
        temp = 0
        if len_b != len(vector):
            return -1
        for index in range(0,len(vector)):
            temp += vector[index]*b[index]
        result.append(temp)
        
    return result