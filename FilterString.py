def CheckLength(Word):
    
    return len(Word)

def FindLongStrings(Words):
    result = None
    result =list(filter(CheckLength,Words))
    return result

def main():
    Value = ["apple","banana","cat","elephant","python"]
    Ans = FindLongStrings(Value)
    print(Ans)

    Ans =FindLongStrings(Words = Value)
    print(Ans)

if __name__ =="__main__":
    main()