import sys

class Queue:
    def __init__(self , size ):
        self.queuesize = size
        self.myqueue = []

    def isFull(self):
        if len(self.myqueue) == self.queuesize:
            return True
            print("queue is full")
        else:
            return False

    def isEmpty(self):
        if self.myqueue == []:
            return True
            print("queue is empty")
        else:
            return False

    def Enqueue(self, value):
            if self.isFull():
                print("queue is full")
            else:
                self.myqueue.append(value)
                print("element enqueued")

    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty")
        else:
            print(self.myqueue.pop(0)) # it will always delete the number at index 0 

    def peek(self):
        if self.isEmpty():
            print("queue is empty")
        else:
            print(self.myqueue[0])

    def deletequeue(self):
        self.myqueue = None
        print("queue is deleted")

    def display(self):
        if self.isEmpty():
            print("Queue is empty")
        else:
            print(self.myqueue)

        

size = int(input("Enter the size of Queue :"))
queobj = Queue(size)

while True:
    print("1. Enqueue Element")
    print("2. Dequeue Element")
    print("3. PeekFront Element")
    print("4. Is Empty")
    print("5. Is Full")
    print("6. Delete queue")
    print("7. Display Oueue")
    print("8. Exit")


    choice = int(input("Enter Your Choice :"))
    if choice == 1:
        value = int(input("enter the value to add in queue :"))
        queobj.Enqueue(value)
    elif choice == 2:
        queobj.dequeue()
    elif choice == 3:
        queobj.peek()
    elif choice == 4:
        queobj.isEmpty()
    elif choice == 5:
        queobj.isFull()
    elif choice == 6:
        queobj.deletequeue()
    elif choice == 7:
        queobj.display()
    elif choice == 8:
        break
    else:
        sys.exit()



