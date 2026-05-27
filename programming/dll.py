class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Doubly_LL:
    def __init__(self):
        self.head = None

    # Insert at last
    def insert_at_last(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # Length
    def length(self):
        count = 0
        temp = self.head

        while temp:
            count += 1
            temp = temp.next

        return count

    # Insert at head
    def insert_at_head(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # Insert at position (1-based)
    def insert_at_ilocation(self, pos, val):
        if pos <= 0:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_at_head(val)
            return

        new_node = Node(val)
        temp = self.head

        for _ in range(pos - 2):
            if temp is None:
                print("Position out of range")
                return
            temp = temp.next

        if temp is None:
            print("Position out of range")
            return

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node

    # Display forward
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    # Delete at last
    def delete_at_last(self):
        if self.head is None:
            print("No nodes to remove")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.prev.next = None

    # Delete at first
    def delete_at_first(self):
        if self.head is None:
            print("No nodes to remove")
            return

        if self.head.next is None:
            self.head = None
            return

        self.head = self.head.next
        self.head.prev = None

    # Delete at position
    def delete_at_ilocation(self, pos):
        if self.head is None:
            print("No nodes to remove")
            return
        elif pos == 1:
            self.delete_at_first()
            return
        elif pos <= 0:
            print("enter loc above 0")
        elif pos == self.length():
            self.delete_at_last()
        elif pos > self.length():
            print("enter pos less than -",self.length())
        else:
            temp = self.head
            cnt = 1

            while temp.next != None and cnt < pos -1:
                temp = temp.next
                cnt = cnt + 1
            
            temp.next.next.prev = temp
            temp.next = temp.next.next


        # temp = self.head
        # for _ in range(pos - 1):
        #     if temp is None:
        #         print("Position out of range")
        #         return
        #     temp = temp.next

        # if temp is None:
        #     print("Position out of range")
        #     return

        # if temp.next:
        #     temp.next.prev = temp.prev

        # if temp.prev:
        #     temp.prev.next = temp.next


dll = Doubly_LL()
dll.insert_at_last('A')
dll.insert_at_last('B')
dll.insert_at_last('C')

dll.display()