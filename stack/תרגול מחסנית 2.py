#1



class Liststack(self):
    def __init__(self):
        self.l =[]

def push(self , val):
    self.l.append(val)

def pop(self):
     return  self.l.pop

def is_empty(self ,val):
     if len(self.l) > 0:
         return False
     return  True






















#3
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListStack:
    def __init__(self, val=None):
        self.top = None


    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node


    def pop(self):
        if self.is_empty():
            return  None
        val = self.top.data
        self.top = self.top.next
        return  val

    def peek(self):
        if self.is_empty():
            return  None
        return self.top.data


    def is_empty(self):
         return self.top is None



l1 = LinkedListStack()
l1.push(9)
l1.push(8)
print(l1)

l2 = LinkedListStack()
l2.push(l1.pop())



