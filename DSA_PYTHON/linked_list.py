# class node :
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# # create nodes
# node_1=node(10)
# node_2=node(20)
# node_3=node(30)

# # Link to the nodes

# node_1.next=node_2
# node_2.next=node_3

# head=node_1
# current=head

# while current:
#     print(current.data,end='-->')
#     current=current.next
# print('None')

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Linked_List:
    def __init__(self):
        self.head=None

# Add new  node at the end
    def append(self,data):
        new_node=Node(data)
        if not self.head:
            self.head=new_node
            return
        current=self.head

        while current.next:
            current=current.next
        current.next=new_node

    def display(self):
        current=self.head
        while current:
            print(current.data,end='->')
            current=current.next
        print("None")
l1=Linked_List()
l1.append(10)
l1.append(20)
l1.append(30)
l1.append(40)
l1.append(50)
l1.display()
       