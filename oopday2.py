'''class employee:
    def __init__(self,emp_name,empid,salary):
        self.emp_name=emp_name
        self.empid=empid
        self.salary=salary
    def display(self):
        print(f"employee name ={self.emp_name},employee id ={self.empid}")

emp1=employee("soham",12,100000)
emp1.display()'''

class bank:
    def __init__(self,balance):
         self.__balance=balance
    def getbalance(self):
         return self.balance
    def setbalance(self,newbal):
         if newbal >=0:
              self.__bal=newbal
         else:
              print("invalid ammpount!! ")

         
         

c1=bank(100)
c1.setbalance(1000)
print(getbalance())
 

