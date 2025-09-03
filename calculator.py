def main() :
    print("Welcome to calculator !!")
    num1 = input("Enter number 1 : ")
    num2 = input("Enter number 2 : ")
    print("press 1 to add ")
    print("press 2 to sub ")
    print("press 3 to mult ")
    print("press 4 to div ")
    userInp = input(" ")
    
    matchDict = {
        "1":add,
        "2":sub,
        "3":mult,
        "4":div
    }
    return matchDict.get(userInp,default)(num1,num2)

def add(a,b):
    print("Inputs : ", a,b)
    a = int(a)
    b = int(b)
    print(a + b)
    return

def sub(a,b):
    print("Inputs : ", a,b)
    a = int(a)
    b = int(b)
    print(a - b)
    return
    
def mult(a,b):
    print("Inputs : ", a,b)
    a = int(a)
    b = int(b)
    print(a*b)
    return

def div(a,b):
    print("Inputs : ", a,b)   
    a = int(a)
    b = int(b)         
    print(a/b)
    return

def default():
    print("Invalid input !!")   
    return
    
if __name__ == "__main__" :
    main()    