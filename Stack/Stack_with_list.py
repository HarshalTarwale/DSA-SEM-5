# stack implementation with list
import sys

class Stack:
    def __init__(self,stacksize):
        self.stacksize = stacksize
        self.mystack = []  #stack initialized 

    def isFull(self):
        if len(self.mystack) == self.stacksize:
            return True
        else:
            return False

    def isEmpty(self):
        if self.mystack == []:
            return True
        else:
            return False

    def push(self, value):
        if self.isFull():
            print("stack is full")
        else :
            self.mystack.append(value)
            print("element pushed")

    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            print(self.mystack.pop())

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top element :",self.mystack[-1])

    def deletestack(self):
        self.mystack =None
        print("Stack is deleted")

    def displaystack(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            print(self.mystack)


size = int(input("enter the size of stack :"))
obj = Stack(size)

while True:
    print("1. push Operation")
    print("2. pop Operation")
    print("3. peek Operation")
    print("4.  is empty")
    print("5. isFull")
    print("6. delete stack Operation")
    print("7. exit Operation")
    print("8. display Operation")

    choice = int(input("Enter Your Choice :"))
    if choice == 1:
        value = int(input("enter the value to push in stack :"))
        obj.push(value)
    elif choice == 2:
        obj.pop()
    elif choice == 3:
        obj.peek()
    elif choice == 4:
        print(obj.isEmpty())
    elif choice == 5:
        print(obj.isFull())
    elif choice == 6:
        obj.deletestack()
    elif choice == 7:
        sys.exit()
    elif choice == 8:
        obj.displaystack()
    else:
        print("Invalid choice. Please try again.")
        
    