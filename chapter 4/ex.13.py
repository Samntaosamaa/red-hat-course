def find_occurrence(a_list, target, occurrence_num):
    count = 0

    for i in range(len(a_list)):
        if a_list[i] == target:
            count += 1

            if count == occurrence_num:
                return i

    raise ValueError("Target not found")


my_list = [10, 20, 10, 30, 10, 40]

print(find_occurrence(my_list, 10, 1))
print(find_occurrence(my_list, 10, 2))
print(find_occurrence(my_list, 10, 3))