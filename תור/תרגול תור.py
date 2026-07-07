# #1
# class AccessQueue:
#     def __init__(self):
#         self.requests = []
#         self.MAX_SIZE = 30
#
#     def add_request(self, soldier_id):
#
#         if len(self.requests) < self.MAX_SIZE:
#             self.requests.append(soldier_id)
#             print(f"בקשה עבור חוגר {soldier_id} התקבלה. מיקום בתור: {len(self.requests)}")
#             return len(self.requests)
#         else:
#             print("התור מלא להיום, לא ניתן לקבל בקשות נוספות.")
#             return None
#
#     def process_next_request(self):
#
#         if not self.is_empty():
#             return self.requests.pop(0)  # מוציאה את האיבר הראשון שנכנס
#         return "אין בקשות בתור."
#
#     def is_empty(self):
#         return len(self.requests) == 0
#
# #2
#
# def question_2(Q):
#     new_q = Queue()
#     temp_list = []
#
#
#     while not Q.is_empty():
#         temp_list.append(Q.dequeue())
#
#
#     for i in range(len(temp_list) - 1):
#         diff = temp_list[i] - temp_list[i + 1]
#         new_q.enqueue(diff)
#
#
#     for item in temp_list:
#         Q.enqueue(item)
#
#     return new_q
#
# #3
# class Queue:
#     def __init__(self):
#         self.items = []
#
#     def is_empty(self):
#         return  len(self.items) == 0
#
#     def enqueue(self, item):
#         self.items.append(item)
#
#     def dequeue(self):
#         if not self.is_empty():
#             return  self.items.pop(0)
#         return None
#     def size(self):
#         return  len(self.items)
#
#     def change(self , x1 ,x2):
#         n= self.size()
#         for _ in range(n):
#             val = self.dequeue()
#             if val ==x1:
#                 val = x2
#             self.enqueue(val)
#         return self.items
#
# #4
# class Queue:
#     def __init__(self):
#         self.items = []
#
#
#     def size(self):
#         return len(self.items)
#
#     def dequeue(self):
#         return self.items.pop(0)
#
#     def enqueue(self, item):
#         self.items.append(item)
#
#     def serge(self):
#         pos_q = Queue()
#         neg_q = Queue()
#         n =self.size()
#         for _ in range(n):
#             val =self.dequeue()
#             if val >= 0:
#                 pos_q.enqueue(val)
#             else:
#                 neg_q.enqueue(val)
#         while pos_q.size() > 0:
#                 self.enqueue(pos_q.dequeue())
#         while neg_q.size() > 0:
#                 self.enqueue(neg_q.dequeue())
#         return  self.items
# #5
#
# class Node:
#     def __init__(self,data):
#         self.data =data
#         self.next =None
#
# class Queue:
#     def __init__(self):
#         self.head = None
#         self.tail =None
#
#
#
#     def enqueue(self ,item):
#         new_node =Node(item)
#         if self.head is None:
#             self.head = new_node
#             self.tail = new_node
#         else:
#             self.tail.next =new_node
#             self.tail =new_node
#
#     def dequeue(self):
#         if self.head is None:
#             return None
#         val = self.head.data
#         self.head =self.head.next
#         return  val



#6
class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def __str__(self):
        return str(self.items)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0) # מוציא את האיבר הראשון (FIFO)
        return None

def question_2(Q):
    new_q = Queue()
    temp_list = []

    while not Q.is_empty():
        temp_list.append(Q.dequeue())

    for i in range(len(temp_list) - 1):
        diff = temp_list[i] - temp_list[i + 1]
        new_q.enqueue(diff)

    for item in temp_list:
        Q.enqueue(item)

    return new_q



tor =Queue()
arr = [ 1,2,5,4,8,7]
for  char in arr:
    tor.enqueue(char)
print(question_2(tor))
print(tor)













#4
