from typing import final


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

#1

def merge(stack ,other_stack):
    new_stack =Stack()
    final_stack = Stack()
    while  not stack.is_empty() and not other_stack.is_empty():
        item = stack.peek()
        item_other = other_stack.peek()
        if item > item_other:
            new_stack.push(stack.pop())
        elif item_other > item:
            new_stack.push(other_stack.pop())
        else:
            new_stack.push( stack.pop())
            new_stack.push(other_stack.pop())
    while not stack.is_empty():
        new_stack.push(stack.pop())
    while not other_stack.is_empty():
        new_stack.push(other_stack.pop())
    while not new_stack.is_empty():
        final_stack.push(new_stack.pop())
    return  final_stack





