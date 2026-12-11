# binary search tree
from collections import deque

'''
Root node	0
Left child	2 * i + 1
Right child	2 * i + 2
Parent node	(i - 1) // 2
'''
def preorder(index):
    if(index<len(data)):
        print(data[index],end= ' ')
        preorder(2 * index + 1)
        preorder(2 * index + 2)
    else: 
        return
def inorder(index):
    if (index<len(data)):
        inorder(2 * index + 1)
        print(data[index],end=' ')
        inorder(2 * index + 2)
    else:
        return 
def postorder(index):
    if (index<len(data)):
        postorder(2 * index + 1)
        postorder(2 * index + 2)
        print(data[index],end=' ')

def level_order(index):
    if index < len(data):
        print(data[index], end=' ')
        level_order(index + 1)

data = [50, 30, 70, 20, 40, 60, 80]
print("Original data ",data)
preorder(0)
print("")
inorder(0)
print("")
postorder(0)
print("")
level_order(0)


