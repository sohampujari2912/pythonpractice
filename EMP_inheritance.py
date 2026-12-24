class emp:
    def __init__(self,empID,role,dept,sal):
        self.empID=empID
        self.role=role
        self.dept=dept
        self.sal=sal
    
    def showdetails(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Employee ID: ",self.empID)
        print("Role: ",self.role)
        print("Department: ",self.dept)
        print("Salary: ",self.sal)

class engineer(emp):
     def __init__(self,name,age,empID,role,dept,sal):
         super().__init__(empID,role,dept,sal) 
         self.name=name
         self.age=age


e1=engineer("soham",22,2601159,"SDE","IT",50000)
e2=engineer("avduth",21,2601160,"SDE2","IT",5000000)

e1.showdetails()
e2.showdetails()             