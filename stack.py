from linked_list import LinkedList

class Stack:
    def __init__(self):
        self.stack = LinkedList()
    
    def is_empty(self):
        return self.stack.size == 0

    def push(self, element):
        self.stack.prepend(element)

    def pop(self):
        if self.is_empty():
            return None
        value = self.stack.HEAD.element
        self.stack.remove_first()
        return value

    def top(self):
        if self.is_empty():
            return None
        return self.stack.HEAD.element