class CIRCULAR_QUEUE:
    def __init__(self,maxSize):
        self.cq = [None]*maxSize
        self.maxSize = maxSize
        self.front = -1
        self.rear = -1

    def isFull(self):
        if self.front == 0 and self.rear + 1 == self.maxSize
            return True
        elif self.rear+1 == self.maxSize


    def isEmpty(self):
        self.front == -1 and self.rear == -1
        
    #  if fyll
    # isempty

    def enqueue(self,val):
        if self.isFull():
            "Q ueue full"
        else if self.rear + 1 = self.maxSize:
            self.rear = 0
        else:
            self.rear ++ 1
        

    """
    checking weather it is full or not
    if i returns false,'cjeck rareis poti
    ting to max S
    if it is true iz
    if it is false,invremental wed milshake
    before accepting elem.. check if print( cintains -1 or not.)
    true,a ssign fron to 0
    atleast insert elem.. due ri surcuar kry rar is po
    """