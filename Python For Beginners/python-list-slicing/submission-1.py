from typing import List

def get_last_three_elements(my_list: List[int]) -> List[int]:
    last_three = len(my_list) - 3
    start = last_three
    return my_list[start:]
        


# do not modify below this line
print(get_last_three_elements([1, 2, 3])) # 3, 2, 1
print(get_last_three_elements([1, 2, 3, 4, 5])) # 5, 4, 3, 2, 1
print(get_last_three_elements([1, 2, 3, 4, 5, 6, 7, 8, 9]))
