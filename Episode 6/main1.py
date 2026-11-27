# try : 
#     number = int(input("Enter Your Number : "))
#     print(10/number)
# except :
#     print("naaaa") # استفاده از try و except وقتی از درستی کد مطمئن نیستیم و یا مممکن است به استثناء ها برخورد کنیم


# try : 
#     number = int(input("Enter Your Number : "))
#     print(10/number)
# except ZeroDivisionError:
#     print("Zero Division Error")
# except ValueError :    
#     print("Value Error") #زمانی که مثلا رشته وارد کنیم خطا میخورد 
# except : 
#     print ("naaaaa")   

# try :
#     number = int(input("Enter Your Number :"))
#     print(10/number)
# except Exception as error :
#     print(error) # برای اینکه بدونیم خطا کجاست بدون اینکه خطا بخوریم



# try :
#     number = int(input("Enter Your Number :"))
#     print(10/number)
# except Exception as error :
#     print(error)
# else :     
#     print ("ok") # زمانی که دچار خطا و استثناء ها نشدیم
    

    
# try :
#     number = int(input("Enter Your Number :"))
#     print(10/number)
# except Exception as error :
#     print(error)
# else : 
#     print("ok")
# finally :
#     print ("Ejra mishe") # finally در هر صورت اجرا میشود 
    
    

# def divide(a,b):
#     if b == 0 :
#         raise ZeroDivisionError("makhraj nabayad sefr bashad")
#     return a / b
# res = divide(10,20)
# print(res) #شخصی سازی خطا
