"""
Top View of binary tree check the vertical traversal of binary tree how we obtained the coordinates of each node 
Similary if we look from the top of a binary tree what all nodes we will see let's take an example 
            6                        -> node 6 coordinates (node,row,col)=(6,0,0)
         //    \\ 
        3        4                   -> node 3 coordinates (3,1,-1), node 4 coordinates(4,1,1)
         \\    //  \\                
           2   9    3                -> node 2 coordinates (2,2,0), node 9 coordinates(9,2,0), node 3 coordinates(3,2,2)
            \\
              9                      -> node 9 coordinates (9,3,-1)
Let's assign the coordinates to each node in the binary tree based on the rule : 
If we move towards left side vertically the column gets decreased (col-1)
If we move towards right side vertically the column gets increased (col+1)
If we move downwards the row will always be increasing (row+1)
Although for top view we donot require the row value we will be needing only the column value 
Intuition: 
we will maintain two datastructure one is queue and another one is dictionary 
Queue datastructure for parsing all the nodes and storing and popping those as we visit them 
Dictionary for storing only those nodes which are being visited for a particular column for the first time 
For above example queue would look like below if we do a dry run : 
queue = (6,0),(3,-1),(4,1),(2,0),(9,0),(3,2),(9,2)
map_dict = {0:6,-1:3,1:4,2:3}
For the Bottom View of a Binary tree we donot need to maintain the first visted node we just need to update the map_dict 

"""


from collections import deque
class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 

class topViewBinaryTree:
    def topviewbinarytree_solution(root):
        map_dict = {}
        queue = deque()
        queue.append((root,0))
        while queue:
            data_tuple = queue.popleft()
            node = data_tuple[0]
            col = data_tuple[1]
            if col not in map_dict:
                map_dict[col] = node.val 
            if node.left:
                queue.append((node.left,col-1)) 
            if node.right: 
                queue.append((node.right,col+1))
        sorted_dict = dict(sorted(map_dict.items()))
        res = sorted_dict.keys()
        return list(res)


class BottomViewBinaryTree:
    def bottom_view_of_binary_tree(root):
        queue = deque()
        map_dict = {}

        queue.append((root,0))
        while queue:
            data_tuple = queue.popleft()
            node = data_tuple[0]
            col = data_tuple[1]
            map_dict[col]=node.val 
            if node.left:
                queue.append((node.left,col-1))
            if node.right:
                queue.append((node.right,col+1))
        sorted_dict = dict(sorted(map_dict.items()))
        res = list(sorted_dict.values())
        return res 

            


