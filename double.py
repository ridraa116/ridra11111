class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoubleLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr

    def delete(self, data):
        curr = self.head
        while curr:
            if curr.data == data:
                if curr.prev:
                    curr.prev.next = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                if curr == self.head:
                    self.head = curr.next
                    if self.head:
                        self.head.prev = None
                return
            curr = curr.next
        print(f"Data {data} tidak ditemukan")

    def displayMaju(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    def displayMundur(self):
        curr = self.head
        if not curr:
            return
        while curr.next:
            curr = curr.next
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.prev
        print("None")


# Contoh penggunaan:
dll = DoubleLinkedList()
dll.insert(10)
dll.insert(20)
dll.insert(30)
dll.insert(40)
dll.insert(50)
dll.insert(60)
dll.insert(70)
dll.insert(80)
dll.insert(90)
dll.insert(100)
print("Display Maju:")
dll.displayMaju()
print("Display Mundur:")
dll.displayMundur()
dll.delete(20)
print("Setelah Hapus 20:")
dll.displayMaju()