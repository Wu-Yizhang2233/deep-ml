import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    
    reshaped_matrix = []
    list_of_elements = []
    for row in a:
        for element in row:
            list_of_elements.append(element)
 
    if len(list_of_elements) != new_shape[0]*new_shape[1]:
        return reshaped_matrix

    for i in range(0,new_shape[0]):
        reshaped_matrix.append(list_of_elements[new_shape[1]*i:new_shape[1]*(i+1)])

    

    return reshaped_matrix
