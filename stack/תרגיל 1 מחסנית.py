from inspect import stack


class Stack(list):

    def is_empty(self):
        # במקום self.list, פשוט נשתמש ב-self כי המחלקה היא רשימה
        return len(self) == 0

    def peek(self):
        if self.is_empty():
            return None
        # ב-list, האיבר האחרון הוא ב-index -1
        return self[-1]

    def push(self, val):
        # מכיוון שאתה יורש מ-list, יש לך כבר את המתודה append
        self.append(val)

    def pop(self):
        # מכיוון שאתה יורש מ-list, יש לך כבר את המתודה pop
        # מומלץ להוסיף בדיקה שהיא לא ריקה כדי למנוע שגיאה
        if self.is_empty():
            return None
        return super().pop()
#2


#3
def print_and_restore(stack):
     new_stack = Stack()
     while not stack.is_empty():
         item = stack.pop()
         new_stack.push(item)
         print(item)
     while  not new_stack.is_empty():
         stack.push(new_stack.pop())

     return stack

s = Stack()
s.push(90)
s.push(78)
print_and_restore(s)


#4

def print_sum(stack):
    new_stack =Stack()
    total = 0
    while stack:
        item  = stack.pop()
        total += item
        new_stack.push(item)
    while new_stack:
        stack.push(new_stack.pop())
    return  stack

#5

def bigger_num(stack):
    new_stack =Stack()
    bigger = stack.peek()
    while stack:
        item = stack.pop()
        if item > bigger:
            bigger = item
        new_stack.push(item)
    while new_stack:
        stack.push(new_stack.pop())
    return  stack , bigger



#6
def is_even_size(stack):
    new_stack = Stack()
    count = 0
    while not stack.is_empty():
        item = stack.pop()
        count += 1
        new_stack.push(item)
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    if count % 2 == 0:
        return  True , stack
    return count % 2 == 0


#7
def count_occurrences(stack, x):
    new_stack = Stack()
    count = 0
    while not stack.is_empty():
        item = stack.pop()
        if item  == x:
           count += 1
        new_stack.push(item)
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    return  count , stack
