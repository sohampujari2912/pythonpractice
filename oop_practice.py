class student:
    college_name="IMCC"
    def __init__(self,name,marks,course):
            self.name=name
            self.marks=marks
            self.course=course
    def display(self):
          print(self.college_name)
          print(self.name)
          print(self.marks)
          print(self.course)

    def get_marks(self):
          print(f"Marks of{self.name} are {self.marks}")

s1=student("soham",[99,89,56,86,82,93,],"MCA")
s1.get_marks()

    
