"""
Terminology:
Node: A class that stores two values - a value and a pointer.
LinkedList: A class that stores a single root Node that may point to other nodes, and also has several implemented methods for accessing the linked list.
DoubleNode: A node that has a value along with two pointers - one pointing forward and one pointing backwards
DoubleLinkedList: Same as LinkedList, except built for DoubleNodes.
"""
class Node():
    """A node class that stores a value and a pointer."""
    def __init__(self, data, n: Node | None = None):
        self.data = data
        self.n = n
    def get_next(self) -> Node | None:
        return self.next
    def set_next(self, n) -> None:
        self.next = n
    def get_data(self) -> any:
        return self.data
    def set_data(self, data) -> None:
        self.data = data
class LinkedList():
    """A linked list of Nodes containing several methods for modifying itself. The last node must point to None."""
    def __init__(self, root: Node | None = None):
        self.root = root
    def __len__(self) -> int:
        """This allows bool(LinkedList) to work, as well as helping lots of other functions and applications."""
        this_node = self.root
        length = 0
        while this_node:
            this_node = this_node.get_next()
            length += 1
        return length
    def __getitem__(self, index: int) -> any:
        """This allows iter(LinkedList), as well as list(LinkedList) to work. This also allows a LinkedList to be accessed in the form LinkedList[n]."""
        if index >= len(self):
            raise IndexError
        if index >= 0:
            this_node = self.root
            for i in range(index):
                this_node = this_node.get_next()
            return this_node.get_data()
        else:
            reversed_lst = self.reverse()
            this_node = reversed_lst[0]
            for i in range(index):
                this_node = this_node.get_next()
            return this_node.get_data()
    @classmethod
    def toLinkedList(cls, lst: list) -> LinkedList:
        """Turns a regular list into a linked list."""
        out = LinkedList(root=Node(lst.pop(0)))
        for i in lst:
            out.addToEnd(Node(i))
        return out
    @classmethod
    def joinLinkedLists(cls, lst1: LinkedList, lst2: LinkedList) -> LinkedList:
        """Joins two linked lists, with the end node of the first list connecting to the root node of the second list."""
        lst1.addToEnd(lst2[0])
        return lst1
    def add(self, data) -> None:
        """Adds a Node containing the input data to the start of the linked list."""
        self.root = Node(data, next=self.root)
    def remove(self, data) -> bool:
        """Finds the first Node containing the input data, and removes it, but not any other Nodes."""
        this_node = self.root
        prev_node = None
        while this_node:
            if this_node.get_data() == data:
                if prev_node:
                    prev_node.set_next(this_node.get_next())
                else:
                    self.root = this_node.get_next()
                self.size -= 1
                return True
            else:
                prev_node = this_node
                this_node = this_node.get_next()
        return False
    def find(self, data) -> Node | False:
        """Finds the first instance of the data in the linked list, and returns the full Node where the data is found."""
        this_node = self.root
        while this_node:
            if this_node.get_data() == data:
                return list(LinkedList(root=this_node))
            else:
                this_node = this_node.get_next()
        return False
    def addToEnd(self, data, n=None) -> None:
        """Adds a node containing the data to the end of the linked list."""
        this_node = self.root
        while this_node.get_next() != None:
            this_node = this_node.get_next()
        this_node.set_next(Node(data, n))
    def insert(self, data, index: int) -> None:
        """Inserts a Node at a specific index. Using an index equal to self.size inserts at the end of the list."""
        if index > self.size:
            raise IndexError
        this_node = self.root
        if index == 0:
            self.root = Node(data, self.root)
        else:
            for i in range(index - 1):
                this_node = this_node.get_next()
            this_node.set_next(Node(data, this_node.get_next()))
    def reverse(self) -> LinkedList:
        """Returns the reversed version of the LinkedList, without actually changing itself."""
        this_as_list = list(self)
        this_as_list.reverse()
        return LinkedList.toLinkedList(this_as_list)
    def rotate(self, k: int) -> LinkedList:
        """Returns the LinkedList after it is rotated k units to the right, without actually changing itself."""
        k %= len(self)
        this_as_list = list(self)
        temp1 = this_as_list[:-(k + 1)]
        temp2 = this_as_list[-(k + 1):]
        temp1.reverse()
        temp2.reverse()
        rotated = temp1 + temp2
        rotated.reverse()
        return LinkedList.toLinkedList(rotated)