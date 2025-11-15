class Stack():
    def createStack(self, s):
        self.size = s
        self.items = [None] * s
        self.top = -1   

    def push(self, x):
        self.top = self.top + 1
        self.items[self.top] = x   
       
        if self.top == self.size -1:
            print("Stack penuh! Tidak bisa push data.")
            return False
        else:
            self.top = self.top + 1
            self.items[self.top] = x
            return True
           


    def pop(self):
        if self.isEmpty():
            print("Stack kosong")
            return None
        else:
            self.top = self.top - 1
            return self.items[self.top + 1]
    
    def isEmpty(self):
        if self.top == -1:
            return True
        else:
            return False
        
    def __str__(self):
      return str(self.items)    
    
stack = Stack()
stack.createStack(5)
#push
stack.push(8)
print(stack)
stack.push(14)
print(stack)
stack.push(12)
print(stack)
print("pop:", stack.pop())
print("pop:", stack.pop())
stack.push(6)
print("pop:", stack.pop())
print("pop:", stack.pop())
print(stack)
stack.push(9)
print(stack)
stack.push(15)
print(stack)
stack.push(16)
print(stack)