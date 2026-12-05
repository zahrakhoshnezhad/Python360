courses = ["python","sqlserver","ai"]

for course in courses :
    print(course)
    
iterator = iter(courses)

while True :
    try :
        item = next(iterator)
    except :
        pass        #ناقص