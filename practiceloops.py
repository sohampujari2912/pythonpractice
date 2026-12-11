'''n=int(input("Enter the value of n:"))
sum=0
i=1
while i<=n:
    sum += i
    i+=1
   
print("sum of n natural numbers for ",n ,"is",sum)
#factorial
n=int(input("Enter the value of n:"))
i=1
fact=1
while i<=n:
    fact *= i
    i+=1
   
print("factorial of ",n,"is",fact)
#search for number x 
a=[5,64,1,6,15,4,56,15,61,65,11,515,165,15,1,520]
x=int(input("Enter the number to be searched "))
for i in a :
    if x==i:
        print("Number found ")
else:
    print("Number not found ")      
 '''
#Even-odd
num=int(input("Enter the number"))
def even(num):
    if num%2==0:
        print("The number is even")

def odd(num):
    if num%2 != 0:
        print("The number is odd")

even()
odd()        