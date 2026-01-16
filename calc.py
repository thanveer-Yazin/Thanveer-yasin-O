a=int(input("enter first num : "))
b=int(input("enter second num : "))

choice=input("enter the operator : ")

print(
     a+b if choice == "+" 
     else a-b if choice== "-" 
     else a*b if choice == "*" 
     else a/b if choice== "/"
     else "invalid "
    )