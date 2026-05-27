class STACK:
    def __init__(self):
        self.s = []
    def push(self,x):
        self.s.append(x)
    def pop(self):
        if self.is_empty(): 
            return "Stack is Empty"
        return self.s.pop()

    def peek_elem(self):
        return self.s[len(self.s)]

    def is_empty(self):
        return len(self.s) == 0
    
    def size(self):
        return len(self.s)
