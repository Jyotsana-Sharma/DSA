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
        
    