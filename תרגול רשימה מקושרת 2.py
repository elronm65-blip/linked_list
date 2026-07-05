from turtledemo.clock import current_day


class Node:
    def __init__(self ,data ):
        self.data = data
        self.next = None



class Linkedlist:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return  self.head is None


    def push(self , val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def append(self,val):
        new_node = Node(val)
        if self.is_empty():
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp =temp.next
        temp.next = new_node

    def delete_first(self):
        if self.is_empty():
            print("הליסט ריק אין מה למחוק!")
            return
        self.head =self.head.next

    def delete_after(self , node):
        if node and node.next:
            val_to_return = node.next.data
            node.next = node.next.next
            return  val_to_return
        return  None

    def find(self ,val):
        temp = self.head
        while temp :
            if temp.data == val:
                return temp
            temp = temp.next
        return None

    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def print_list(self):
        current =self.head
        while current:
            print(current.data, end=" -> ")
            current =current.next
        print("None")

    def find_index(self , index):
        if index < 0 :
            return None
        current =self.head
        count = 0
        while current:
            if count == index :
                return current
            current = current.next
            count += 1
        return  None




l1 = Linkedlist()
l1.push(90)
print(Linkedlist.is_empty(l1))

l2 = Linkedlist()
print(l2.is_empty())