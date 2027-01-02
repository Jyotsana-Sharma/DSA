"""
Right side view of a binary tree intuition : 
last node of every level will be the right side of binary tree 
reverse the logic : 
travel or traverse from right to left at every level, the first node from every level will be the right view
we can apply traversal either recursive or iterative 
for recursive we know preorder,postorder and inorder
for iterative we know level order
Why we cannot do level wise order traversal in this case?
Time complexity O(n) and space complexity(worst case) will be really high
In recursive one Time complexity O(n) but for space complexity will be O(height of tree)

"""
class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
    def rightSideView(self, root):
        res = []

        def dfs(depth,node):
            if node is None:
                return 
            if depth == len(res):
                res.append(node.val)
            dfs(depth+1,node.right)
            dfs(depth+1,node.left)
        
        dfs(0,root)
        return res

    def leftSideView(self,root):
        res = []

        def dfs(node,level,res):
            if node is None:
                return 
            if len(res)==level:
                res.append(node.val)
            
            dfs(node.left,level+1,res)
            dfs(node.right,level+1,res)
        return res 
        
    