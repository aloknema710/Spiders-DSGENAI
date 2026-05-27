class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

'''
    1. It is a Unique Linear Dynamic Data Structure created with the help of nodes and links between them in bi-directional as 
        well as circular manner
    2. In this node contains 3 fields like data, next, prev

    1005|'A'|1002 <=> 1001|'B'|1003 <=> 1002|'C'|1004 <=> 1003|'D'|1001

    3. In this head node, initially it is none and holds the address of first node
    4. Each Node's next field holds the address of it's next node and previous link holds address of previous node
    5. In this last node's next field holds first node's address and first one's previous holds add.. of last Node

    ex-
    used to travel between multiple tabs opened in an operating system.
    used in caroussel functionality in a web application(silders)
'''


class Circular_Dll():
    def __init__(self):
        self.head = None

    def insert_at_last(self,val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
            newNode.next = newNode
            newNode.prev = newNode

        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            newNode.prev = temp
            temp.next = newNode
            newNode.next = self.head
            self.head.prev = newNode

    def display(self):
        if self.head is None:
            print("No Nodes in C_Dll is empty")
            return

        temp = self.head
        while True:
            print(temp.data, end=" <=> ")
            temp = temp.next
            if temp == self.head:
                break
        print(self.length())

    def insert_at_head(self,val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
            newNode.next = newNode
            newNode.prev = newNode
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = newNode
            newNode.next = self.head
            self.head.prev = newNode
            newNode.prev = temp

    
    def length(self):
        if self.head is None:
            print("No Nodes in C_Dll")
            return 0
        else:
            temp = self.head
            cnt = 0
            while temp:
                cnt = cnt + 1
                temp = temp.next
                if temp == self.head:
                    break
            
            return cnt
        

    def insert_at_iloc(self,pos,val):
        if self.head is None:
            print("No Nodes in C_Dll")
            return
        elif pos < 0:
            print('enter loc above 0')
        elif pos > self.length():
            print('position out of range')
        elif pos == 1:
            self.insert_at_head(val)
        elif pos == self.length() + 1:
            self.insert_at_last(val)

        else:
            newNode = Node(val)
            temp = self.head
            cnt = 1
            # for _ in range(1,pos):
            #     temp = temp.next
            while temp.next != self.head and cnt < pos - 1:
                temp = temp.next
                cnt = cnt + 1


            newNode.next = temp.next
            newNode.prev = temp
            temp.next.prev = newNode
            temp.next = newNode

    def delete_at_last(self):
        if self.head is None:
            print("No Nodes in C_Dll")
        else:
            temp = self.head
            while temp.next.next != self.head:
                temp = temp.next

            temp.next.next = None
            temp.next.prev = None
            temp.next = self.head
            self.head.prev = temp

    def delete_at_first(self):
        if self.head is None:
            print("No Nodes in C_Dll")
        elif self.length() == 1:
            self.head = None
            return
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            temp.next = self.head.next
            self.head.next.prev = temp
            self.head = self.head.next

    def delete_at_loc(self, pos):
        if self.head is None:
            print("No Nodes in C_Dll")
            return
        
        length = self.length()

        if pos < 1 or pos > length:
            print("Position out of range")
            return

        # delete first node
        if pos == 1:
            self.delete_at_first()
            return

        # delete last node
        if pos == length:
            self.delete_at_last()
            return

        # delete in between
        temp = self.head
        cnt = 1

        while cnt < pos:
            temp = temp.next
            cnt += 1

        temp.prev.next = temp.next
        temp.next.prev = temp.prev

        temp.next = None
        temp.prev = None
            

    def search(self, key):
        if self.head is None:
            print("No Nodes in C_Dll")
            return -1

        temp = self.head
        pos = 1

        while True:
            if temp.data == key:
                return pos
            temp = temp.next
            pos += 1
            if temp == self.head:
                break

        return -1

cdll = Circular_Dll()
cdll.insert_at_last(30)
cdll.insert_at_last(50)
cdll.insert_at_last(40)
cdll.insert_at_last(20)

cdll.display()
# print(cdll.length())

cdll.insert_at_iloc(3,10)
cdll.insert_at_iloc(4,70)
cdll.display()
# print(cdll.length())

cdll.delete_at_last()
cdll.display()

cdll.delete_at_first()
cdll.display()
# cdll.delete_at_first()
# cdll.display()
# cdll.delete_at_first()
# cdll.display()
# cdll.delete_at_first()
# cdll.display()


print("Position of 40:", cdll.search(40))
print("Position of 100:", cdll.search(100))

cdll.delete_at_loc(2)
cdll.display()