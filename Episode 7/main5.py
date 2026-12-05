# list1 =[]
# for i in range (1,100000001):
#     list1.append(i)
# print(list)    


def shomarande():
    print("start")
    yield 1
    print("again")
    yield 2
    print("end")
    yield 3
text = shomarande()
print(next(shomarande()))
print(next(shomarande()))
print(next(shomarande()))