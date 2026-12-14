"""
For a binary tree like below : 

     1
    /  \
   2    3
  / \  / \
 4   5 6  7

Result : 1 -> 3 -> 2->4 ->5->6->7 
Method: 
Using a queue data structure for storing the root of the tree 
List : storing a zig zag traversal and will be returning the result 
Keeping a flag variable for the direction if we are moving from left to right or right to left
flag = 0 for left to right traversal 
flag = 1 for right to left traversal 
"""
from collections import deque
class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
    

def zig_zag_traversal(root):
    res = []
    if root is None:
        return res
    flag = False #for  left to right 
    queue = deque([root]) # queue for parsing the data and popping the data 
    

    while queue:
        #list to store the elements from left to right and right to left while traversing the nodes
        list_of_lr_to_rl = []

        for _ in range(len(queue)):
         
            if not flag:
                node = queue.popleft() # popleft pops the element from left to right which is FIFO it follows
                #append the popped node in the list first
                list_of_lr_to_rl.append(node.val)
                #append the popped node's left and right child if any to the queue now 
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            else:
                #popping the top most element / the element from the last since the flag is now false which means left to right
                node = queue.pop()
                #appending popped node's value to the the level wise tracking list 
                list_of_lr_to_rl.append(node.val)
                #appending the popped node's left and right child if any to the queue now that too at the starting index 
                if node.left:
                    queue.appendleft(node.left)
                if node.right: 
                    queue.appendleft(node.right)
            flag = not flag 
            res.append(list_of_lr_to_rl)
    return res

#traversing and printing the result pending
                
      
        
        




    
    

