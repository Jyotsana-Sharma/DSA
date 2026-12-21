"""
Vertical traversal in trees:
       1                       -> Level 1, vertical 0 
     /    \                    -> Level 2, vertical -1 
    2      3                   -> Level 3, vertical -2 
   / \    /  \
  4   10  9   10               -> Level 4, vertical -2  
   \
    5                          -> Level 5, vertical -1 
     \
      6                        -> Level 6, vertical 0  
In vertical traversal of a tree we need to know the level wise traversal first 
I have already added level in above example tree
Now we need to have vertical that is vertices the root node one is 0 and as we move leftwards we decrement the number
as we move rightwards we increment the number 
so we get the coordinates for each node 
root node 1 is (0,0) x-axis coordinate is vertical and y-axis coordinate is level 
Row : How far down the node is 
Column : How far right or left node is 
We need to group nodes that belong to the same vertical column, also if two nodes occupy the same row and column, sort them by their values.
We will be assigning the coordinates as follows: 
Root always starts at (0,0)
Left child moves to (row+1,col-1)
Right child moves to (row+1,col+1)
ort nodes using :
1. First, sort by column.
2. If columns are equal, sort by row.
3. If both column and row are equal, sort by node value.
Code Logic:
Step 1: Do the DFS Traversal and parse all nodes column, row and value of that node in a list 
Step 2: Sorting : 
-> We had our list of nodes with column, row and its node value from step 1 
-> Start sorting the list with the collected nodes using below steps:
a) By column from left to right 
b) By row from top to bottom 
c) Then by value if there is same value of row and column 
Why use BFS instead of DFS here?
Let's imagain if I have two nodes in the same column but at the different level 
BFS maintains the level order automatically within a level left to right ordering 
DFS also can solve the vertical ordering but we would be requiring to explicitly store the and sort the row and position information 
Vertical Order Traversal: BFS + column dictionary.
Vertical Traversal: coordinates (row, column) + sorting.
"""
from collections import defaultdict, deque
class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
    
    def verticaltraversal(self,root):
        if not root:
            return []

        nodes = []

        def dfs(node, row, col):
            if not node:
                return

            nodes.append((col, row, node.val))

            dfs(node.left, row + 1, col - 1)
            dfs(node.right, row + 1, col + 1)

        dfs(root, 0, 0)

        nodes.sort()

        result = []
        prev_col = None

        for col, row, value in nodes:
            if col != prev_col:
                result.append([])
                prev_col = col

            result[-1].append(value)

        return result