def add_two_numbers() -> int:
    user_input = input()
    string_list = user_input.split(",")
    int_list = []
    for c in string_list:
        int_list.append(int(c))
    
    return sum(int_list)




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
