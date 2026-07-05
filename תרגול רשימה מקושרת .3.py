#1
def get_sum(self):
    total =0
    current = self.head
    while current:
        total += current.data
        current = current.next
    return  total
#2
def nums_or_str(self):
    num_list = Linkedlist()
    str_list = Linkedlist()
    current =self.head
    while current:
        if isinstance(current.data,(int ,float)):
            num_list.append(current.data)
        elif isinstance(current.data,str):
            str_list.append(current.data)
        current =current.next
    return    num_list ,   str_list

#3


#4

#5
def remove_all(self ,value):
    while self.head and self.head.data == value:
        self.head = self.head.next
    if self.head is None:
        return
    current =self.head
    while current:
        if current.next == value:
            current.next = not current.next
        else:
            current = current.next
    return current


def is_balanced(string):
    open_count = 0
    close_count = 0




        # בדיקה תוך כדי תנועה: אם נסגרו יותר ממה שנפתחו


    # בדיקה בסוף: האם מספר הסוגריים הפתוחים שווה לסגורים


def lll(str):
    stack =[]
    for char in str:
        if char == "(" or "[" or "{":
            stack.append(char)
        if char == ")" ,or "]" or,"}":
            if char != stack.pop:
                return False
    return True


def is_balanced(s):
    stack = []
    # מילון שעוזר לנו לדעת מה ה"זוג" של כל סוגר סגור
    mapping = {')': '(', ']': '[', '}': '{'}

    for char in s:
        # אם זה סוגר פותח - דוחפים למחסנית
        if char in "([{":
            stack.append(char)
        # אם זה סוגר סגור
        elif char in ")]}":
            # בודקים אם המחסנית ריקה (סוגר סגור בלי פותח)
            if not stack:
                return False
            # מוציאים את האחרון מהמחסנית
            top_element = stack.pop()
            # בודקים אם הסוגר ששלפנו מהמחסנית הוא הפותח המתאים
            if mapping[char] != top_element:
                return False

    # בסוף, המחסנית חייבת להיות ריקה
    return len(stack) == 0

class Stack(list):

    def is_empty(self):
        return len(self.list) == 0

    def peek(self):
        if self.is_empty():
            return  None
        return  self[-1]

    def push(self ,val):
        self.append(val)


    def pop(self):
        return self.list.pop()
    