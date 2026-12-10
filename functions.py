
def converter(amt):
    inr=amt*92.59
    print(amt," USD -->",inr,"INR")

converter(100)

def factorial(n):
    fact=1
    for i in range(1,n+1):
     fact *= i
    return fact

print(factorial(5))     