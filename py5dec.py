# #palindrome
# list1=[1,2,1]
# copy_l1=list1.copy()
# if list1==copy_l1:
#     print("is palindrome")
# else:
#     print( "not a palindrome")
        
# i=100
# while i>=1:
#     print(i) 
#     i-=1
# i=int(input("Enter a number"))
# a=1
# while a<=10:
#     print(i*a)
#     a+=1
# list=[12,3,45,78,87,7587,54,23,54,22]
# idx=0
# while idx<len(list):  
#     print(list[idx],end=" ")
#     idx+=1
#searching inside a tuple
n=int(input("Enter the number to search: ")) 
tuple=(12,3,45,78,87,7587,54,23,54,22)
i=0
found=False
while i<len(tuple):
   if (tuple[i]==n):
     print(f"Number found at {i}th index" )
     found=True
     break
   else:
     i+=1
     
if found==False:
  print("Element not in tuple")