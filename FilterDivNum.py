def divisible(n):

    return n % 3 ==0 and n % 5== 0

def divisible_by(Num): 
    return list(filter(divisible,Num))

Numbers = [10,20,30,40,50]
result = divisible_by(Numbers)

print("Numbers divisible by both 3 and 5:",result)

