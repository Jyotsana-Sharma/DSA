#Structure of a Binary Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None

from collections import deque
class Solution:

    def isleaf(self,node):
            """
            Since we need to exclude the leaf nodes so this function helps in checking if the node is a leaf node or not
            """
            return node.left is None and node.right is None

    def leaftraversal(self,root,queue):
            """
            This we are using to track the leaf nodes in a binary tree this is basically our inorder traversal same implementation
            """
            stack = []
            curr = root 
            while curr or stack:
                while curr:
                    stack.append(curr)
                    curr = curr.left 
                curr = stack.pop()
                if self.isleaf(curr):
                    queue.append(curr.data)
                curr = curr.right

    def leftboundary(self,root,queue):
            """
            This function checks for the node if that is left node and if that is not leaf node then it adds to the queue
            here the root param is already the left node of the root
            Also the current node first checks if the left node is there if that is there then it moves the current node there otherwise to the right node 
            """
            current_node = root
            while current_node: 
                if not self.isleaf(current_node):
                    queue.append(current_node.data)
                if current_node.left:
                    current_node = current_node.left 
                else:
                    current_node = current_node.right


    def rightboundary(self,root,queue):
            """
            this function is for right node of the root node it traverses all the right side boundary nodes 
            if there is a right node then it moves there first and if right node is not there then it moves to left node 
            """
            current_node = root
            temp = []
            while current_node:
                if not self.isleaf(current_node):
                    temp.append(current_node.data)
                if current_node.right:
                    current_node = current_node.right
                else:
                    current_node = current_node.left
            queue.extend(reversed(temp))
            
    def boundaryTraversal(self,root):
        if root is None:
                    return []

        res = []
        if not self.isleaf(root):
            res.append(root.data)

        if root.left:
            self.leftboundary(root.left, res)

        self.leaftraversal(root, res)

        if root.right:
            self.rightboundary(root.right, res)

        return res



node = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node5 = Node(5)
node6 = Node(6)
node7 = Node(7)
node8 = Node(8)
node9 = Node(9)
node.left = node2 
node.right = node3 
node2.left = node4 
node2.right = node5 
node5.left = node8 
node5.right = node9 
node3.left = node6 
node3.right = node7 
node4.left = None 
node4.right = None 
node8.left = None 
node8.right = None 
node9.left = None 
node9.right = None 
node6.left = None 
node6.right = None 
node7.left = None 
node7.right = None 

obj = Solution()   
res = obj.boundaryTraversal(node)    
print(res)
        
        
        
        