import math
def add(a,b):
    result = a+b
    return result 
def mul(a,b):
    result=a*b
    return result 
def sin(angle):
    return math.sin(angle)
def dis(x1,x2,y1,y2):
    return math.sqrt(((x2-x1)**2 ) + ((y2-y1)**2))
print("we have the following options in our math calculator. 1. Addition 2. Multiplication\n 3.Sin Value of a Angle\n 4.Distance between two points")
print("please choose one option")
inp=int(input())
if(inp==1):
    a=int(input("Enter a number"))
    b=int(input("Enter a number"))
    print(add(a,b))
elif(inp==2):
    a=int(input("Enter a number"))
    b=int(input("Enter a number"))
    print(mul(a,b))
elif(inp == 3):
    a=int(input("Enter am angle"))
elif(inp==4):
    x1=int(input("enter x coordinate x1"))
    x2=int(input("Enter x coordinate x2"))
    y1=int(input("Enter y coordinate y1"))
    y2=int(input("Enter y coordinate y2"))
    print(dis(x1,x2,y1,y2))
