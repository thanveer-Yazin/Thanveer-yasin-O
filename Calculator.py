#build a simple Calculator

calc1=float(input("Enter a number:"))
calc2=float(input("Enter the next number:"))
print(f"1.add\n 2.sub\n 3.multy\n 4.div")
choice=int(input("enter your choice:"))

def calculator():
    if choice==1:
        result=calc1+calc2
    elif choice==2:
        result=calc1-calc2
    elif choice==3:
        result=calc1*calc2
    elif choice==4:
        result=calc1/calc2
    else:
        result="invalid choice"
        return result
print(calculator())

