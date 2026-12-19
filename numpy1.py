import numpy as np

# # #marks=np.array([10,25,56,78,32])
# # #print(marks)
# # #print(marks.ndim) prints total no of dimentions
# # #array function
# # # print(np.zeros((3,3)))
# # # print(np.ones((2,4)))
# # # print(np.arange(1,11))
# # #print(np.linspace(1,100,5))

# # #indexing and slicing
# # print(marks[0])#marks of first student
# # print(marks[:,1])#marks of second sub
# #aggregartion function
# print(marks.sum())
# print(marks.mean())
# print(marks.min())
# print(marks.max())
#axis operation
#print(marks.mean(axis=0))# subject wise average 
students=np.array(["sneha","minakshi","darshana","riya","harshita"])
marks=np.array([15,43,44,75,72],[45,46,86,98,12],[50,89,57,63,72],[78,85,96,88,82],[59,65,74,72,8])
#student wise average
stud_avg=marks.mean(axis=1)
print(stud_avg)

#Number of  failed students
failed=(marks<40).sum(axix=1)
print(failed)
#need support
sup=students[stud_avg<50]
print(sup)
#higgest marks in all subjects
high=marks.max(axis=0)
print(high)
#lowest marks
low=marks.min(axis=0)
print(low)
#find the total marks obtained by each student
total_marks=marks.sum(axis=1)
print("Total marks: ",total_marks)
for i in range (len(students)):
    print(students[i],total_marks[i])
#identify students scoring above 75% average 
students_avg=marks.mean(axis=1)
print("students average: ",student_avg)
top_student= students(students_avg>75)
print 
#add Grace marks without allowing any marks to exceed 100
