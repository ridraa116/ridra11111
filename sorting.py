class list:
    def __init__(self, data):
        self.data = data

    def __str__(self):
        return str(self.data)  
    def insertionSort(self):
        for j in range(1, len(self.data)):
            key = self.data[j]
            i = j - 1
            while i > -1 and key < self.data[j]:
                self.data[j + 1] = self.data[j]
                j -= 1
            self.data[i + 1] = key