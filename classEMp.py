class employee:
    def __init__(self,name,salary,company):
        self.name=name
        self.salary=salary
        self.company=company
    def display(self):
        print("name =",self.name) 
        print("salary =",self.salary) 
        print("company =",self.company,"\n")   
e1=employee("rahul",1000,"tcs")
e2=employee("priya",10000,"tcs")
e3=employee("amit",100000,"tcs")
e1.display()
e2.display()
e3.display()


