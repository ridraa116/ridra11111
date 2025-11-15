class Node():
    def __init__(self, data):
        self.data = data
        self.next = None

class linkedlist:
    def __init__(self,):
        self.head = None

    def insert_sorted(self, data):
        new_node = Node(data)

        if self.head is None or data < self.head.data:
            new_node.next = self.head
            self.head = new_node
            return
        
        current = self.head
        while current.next is not None and current.next.data < data:
            current = current.next  
        
        new_node.next = current.next
        current.next = new_node

    def insert_front(self, data):
        new_node = Node(data)

        new_node.next = self.head

        self.head = new_node

    def delete(self, data):
        if self.head is None:
            print("List kosong, tidak ada data yang bisa dihapus.")
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        if current.next is None:
            print(f"Data {data} tidak ditemukan dalam list.")
            return
        current.next = current.next.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end=", ")
            current = current.next
        print("None")
print('\n')


start = linkedlist()
print("data awal:")
start.insert_sorted(33)
start.delete(33)
start.insert_sorted(66)  
start.insert_sorted(55)
start.insert_sorted(44)
start.display()
print("setelah delete")
start.insert_front(67)
start.display()
print("setelah insert front")
start.delete(55)     
start.display()                                                                                                                                                                                   
start.delete(44)
start.display()