# Node structure
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None


# Stack class
class myStack:
    def __init__(self):
        
     # initially stack is empty
     self.top = None
     def push(self, x):
     temp = Node(x)
     temp.next = self.top
     self.top = temp
    def pop(self):
   
      if self.top is None:
        print("Stack Underflow")
        return -1

    temp = self.top
    self.top = self.top.next
    val = temp.data

    del temp
    return val
