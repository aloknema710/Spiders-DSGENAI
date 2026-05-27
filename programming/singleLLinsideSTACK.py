class Node:
    def __init__(self,data):
        self.data = data
        self.addr = None

class Stack_Linked_List():
    def __init__(self):
        self.head = None

    def push(self, val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
        else:
            newNode.addr = self.head
            self.head = newNode

    def pop(self):
        if self.head is None:
            print('no node to pop')
        else:
            self.head.addr = 


    def display(self):
        if self.head is None:
            print('no node to display')
        else:
            temp = self.head
            while temp:
                print(temp.data)
                temp = temp.addr

            print()
    

sll = Stack_Linked_List()
sll.push('a')
sll.push('b')
sll.push('c')
sll.push('d')

sll.display()

sll.pop()
sll.display()