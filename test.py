numbers_list=[1,2,3,4,5]
string_numbers_list=[]
for number in numbers_list:
    string_numbers_list.append(str(number))
print("| ".join(string_numbers_list))