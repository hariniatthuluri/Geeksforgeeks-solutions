''' Structure of Linked List Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def deleteNode(self, head, x):
        #code here
        if head==None:
            return None
        if x==1:
            return head.next
        temp=head
        for i in range(x-2):
            temp=temp.next
        temp.next=temp.next.next
        
        return head