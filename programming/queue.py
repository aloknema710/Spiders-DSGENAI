class Queue:
    def __init__(self,maxSize):
        self.q = []
        self.maxSize = maxSize
        # self.i = -1
        # self.j = -1

    def isFull(self):     # returns bool for weather queue's capacity is filled or not
        if len(self.q) == self.maxSize:     #check if friendlyindexnext to the rain
            return True
        else:
            return False
        
    def isEmpty(self):    # returns true when queue has 0 elems.. / false
        if len(self.q) == 0:
            return True
        else:
            return False

    def enqueue(self,val):   # used to insert elems.. at rear end
        if self.isFull():
            return "Queue is full"
        else:
            self.q.append(val)

    def display(self):   # display all elems.. of queue
        if self.isEmpty():
            print("Queue has no elems...")
        else:
            print(self.q[0])
    
    def dequeue(self):  # used to remove elems from front end
        if self.isEmpty():
            print("Queue has no elems... to remove")
        else:
            self.q1.pop()

    def peek_elem(self):   # used to display 1s or 2nd elems from queue
        return self.q[len[self.q]]





q1 = Queue(5)
q1.enqueue('A')
q1.enqueue('B')
q1.enqueue('C')
q1.enqueue()
q1.enqueue('C')

'''
1. It is a linear dynamic data structure, in this elemnts are arranged one after another in a sequential manner.
2. q follows the principle of FIFO(first in first out).
3. in this insertion starts at rear end of list, while deletion is happening at another end called front end.
4. in this it can handle homo + hetero elements
5. types - 1.Linear queue - simple q where elems.. are arranged in a sequential manner with or withour limited size.
           2.Circular Queue - in this, we need to create a new q with limited size, when q is created all cell values must be none
                            need to have 2 variables front and rear end which handles insertion deletion
           3.Priority Queue - q ehich works on the priority level of given elems..

Circular,
In this elments awew arranged in a circular mann
if this insessoulemes.
vreate a queu -''''''with  
take 2 caeidaleand ra        
           '''
# all cell alues miydt be bibe