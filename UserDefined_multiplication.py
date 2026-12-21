def Multiplication(No1,No2):
 Result= 0

 Result=No1 * No2
 return Result


def main():
 
 Value1=int(input("Enter first no=:"))
 Value2=int(input("Enter second no="))

 Ans =Multiplication(Value1,Value2)


 print("Multiplication is=",Ans)


if __name__ == "__main__":
    main()