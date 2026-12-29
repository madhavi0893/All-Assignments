DivisibleBy = lambda No : True if No % 5 == 0 else False



def main():

    Value = int(input("Enter a Number:"))

    Ans = DivisibleBy(Value)

    print(Ans)


if __name__ == "__main__":
    main