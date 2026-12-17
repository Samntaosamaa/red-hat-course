def boost_values(num, dictionary):
    for key in dictionary:
        dictionary[key] += num

    return dictionary


my_dict = {"a": 10, "b": 20, "c": 30}

print(boost_values(5, my_dict))