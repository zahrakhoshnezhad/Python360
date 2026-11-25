while True :
    
    user_input = input("Enter Your Number : ")
    if str(user_input) == "exit" :
        print ("exit")
        break 

    if int(user_input) < 2 :
        print("Aval Nist...")
    else :
        for i in range(2 , int(user_input)) :    
            if int (user_input) % i == 0 :
                print("Aval Nist ...")
                break
        else :
            print(" Aval Ast ... ")
        #چاپ اعداد اول