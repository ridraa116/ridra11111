class NodeC:
    def __init__(self, data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = NodeC(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
        else:
            curr = self.head
            while curr.next != self.head:
                curr = curr.next
            curr.next = new_node
            new_node.next = self.head
    def delete(self, data):
        if not self.head:
            return
        curr = self.head
        prev = None
        while True:
            if curr.data == data:
                if prev:
                    prev.next = curr.next
                else:
                    tail = self.head
                    while tail.next != self.head:
                        tail = tail.next
                    if self.head == self.head.next:
                        self.head = None
                    else:
                        tail.next = self.head.next
                        self.head = self.head.next
                return
            prev = curr
            curr = curr.next
            if curr == self.head:
                break
        print(f"Data {data} tidak ditemukan")

    def displayCircular(self):
        if not self.head:
            return
        curr = self.head
        count = 0
        print("Circular Display):")
        while count < 10:
            print(curr.data, end=" -> ")
            curr = curr.next
            count += 1
        print("... (loop berlanjut)")



cll = CircularLinkedList()
cll.insert(1)
cll.insert(2)
cll.insert(3)
cll.insert(4)
cll.insert(5)
cll.insert(6)
cll.insert(7)
cll.insert(8)
cll.insert(9)
cll.insert(10)
cll.displayCircular()
cll.delete(2)
cll.displayCircular()