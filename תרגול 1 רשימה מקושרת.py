#
# #1
#
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
# head = Node(1)
# second = Node(2)
# third = Node(3)
#
# head.next = second
# second.next = third
#
# print(head.next.data)
# print(third.data)

#2

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
# # 1. יצירת שני הצמתים
# node1 = Node(5)
# node2 = Node(10)
#
# print(f"לפני השינוי: node1 הוא {node1.data}, node2 הוא {node2.data}")
#
# # 2. ביצוע הפעולה מהתמונה
# node1 = node2
#
# # 3. בדיקה מה קרה
# print(f"אחרי השינוי: node1 הוא {node1.data}, node2 הוא {node2.data}")
#
# # הוכחה ששניהם מצביעים על אותו אובייקט בזיכרון:
# if node1 is node2:
#     print("שימו לב: node1 ו-node2 מצביעים כעת בדיוק על אותו אובייקט בזיכרון!")

# #3
#
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
# # יצירת הצמתים
# x = Node(10)
# y = Node(20)
#
# # יצירת הקשרים:
# # x מצביע על y
# # y מצביע חזרה על x
# x.next = y
# y.next = x
#
# # הדפסה:
# # x.next זה y
# # y.next זה x
# # x.next.next מחזיר אותנו ל-x, והערך שלו הוא 10
# print(x.next.next.data)

#4

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
# a = Node(1)
# b = a          # b ו-a מצביעים כעת לאותו אובייקט בזיכרון
# a.data = 2     # שינוי הערך דרך a משפיע גם על b
# print(b.data)  # ידפיס 2
# b.data = 3     # שינוי הערך דרך b משפיע גם על a
# print(a.data)  # ידפיס 3


#5

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node("Hello")
tail = Node("World")
head.next = tail

print(head.data)    # יודפס: Hello
head = head.next    # המשתנה head כעת מצביע על ה-tail
print(head.data)    # יודפס: World


#6

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

first = Node("א")
second = Node("ב")
third = Node("ג")

first.next = second
second.next = third

temp = first
while temp:
    print(temp.data, end="")
    temp = temp.next  