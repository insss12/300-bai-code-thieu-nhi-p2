dictionary = {"name" : "John", "age" : 18}
xoa=input("enter")
if xoa in dictionary:
    dictionary.pop(xoa)
print(dictionary)