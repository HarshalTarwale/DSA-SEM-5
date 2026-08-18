class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def addend(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node # assing the address
            self.tail = new_node # assing the tail pointer 

    def displayll(self):
        while self.head != None:
            print("|",self.head.data,"|","->", end="")
            self.head = self.head.next

    def addbegning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def search(self, value):
        current = self.head
        index = 0
        while current != None:
            if current.data == value:
                print(f"Found: {current.data} at index: {index}")
                return
            current = current.next
            index += 1
        print("not found")

llobj = LinkedList()

llobj.addend(10)
llobj.addend(20)
llobj.addend(30)

llobj.addbegning(40)

llobj.search(40)

llobj.displayll()

