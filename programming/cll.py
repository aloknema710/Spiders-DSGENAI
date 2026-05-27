class Node:
    def __init__(self, data):
        self.data = data
        self.addr = None


class Circular_LL:
    def __init__(self):
        self.head = None

    # Insert at last
    def insert_at_last(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            new_node.addr = self.head
            return

        temp = self.head
        while temp.addr != self.head:
            temp = temp.addr

        temp.addr = new_node
        new_node.addr = self.head

    # Length of circular linked list
    def length(self):
        if self.head is None:
            return 0

        count = 1
        temp = self.head.addr
        while temp != self.head:
            count += 1
            temp = temp.addr
        return count

    # Insert at specific location (1-based index)
    def insert_at_ilocation(self, pos, val):
        if pos <= 0:
            print("Invalid position")
            return

        new_node = Node(val)

        if pos == 1:
            self.insert_at_head(val)
            return

        temp = self.head
        for _ in range(pos - 2):
            temp = temp.addr
            if temp == self.head:
                print("Position out of range")
                return

        new_node.addr = temp.addr
        temp.addr = new_node

    # Insert at head
    def insert_at_head(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            new_node.addr = self.head
            return

        temp = self.head
        while temp.addr != self.head:
            temp = temp.addr

        new_node.addr = self.head
        temp.addr = new_node
        self.head = new_node

    # Display list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        while True:
            print(temp.data, end=" -> ")
            temp = temp.addr
            if temp == self.head:
                break
        print("(head)")

    
    def delete_at_last(self):
        if self.head is None:
            print('no nodes to remove')
        else:
            temp = self.head
            while temp.addr.addr != self.head:
                temp = temp.addr
            temp.addr = temp.addr.addr

    def delete_at_first(self):
        if self.head is None:
            print('no head to remove')

        else:
            temp = self.head
            while temp.addr != self.head:
                temp = temp.addr
            
            temp.addr = self.head.addr
            self.head = self.head.addr

    def delete_at_ilocation(self, pos):
        if self.head is None:
            print('no node to remove')

        if pos == 1:
            self.delete_at_first()
            return

        # for i in range(pos-2):



        


# Example usage
cll = Circular_LL()
cll.insert_at_last(10)
cll.insert_at_last(20)
cll.insert_at_last(30)

cll.insert_at_head(5)
cll.insert_at_ilocation(3, 15)

cll.display()
print("Length:", cll.length())

cll.delete_at_last()
cll.display()

cll.delete_at_first()
cll.display()

cll.delete_at_ilocation(2)
cll.display()


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.addr = None

# class Circular_LL:
#     def __init__(self):
#         self.head = None
#     def insert_at_last(self, val):

#     def length()
        
#     def insert_at_ilocation():

#     def insert_at_head():

#     def insert_at_last():

#     def display():

#     def delete_at_last(self)
        

# cll = Circular_LL()


# wap to push the single linked list inside a stack ds