class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
    
def isSameTree(root1,root2):
    if root1 is None and root2 is None:
        return True 
    if root1 is None or root2 is None:
        return False 

    if root1.val!=root2.val:
        return False 
    
    left_check = isSameTree(root1.left,root2.left)
    right_check = isSameTree(root1.right, root2.right)
    return left_check and right_check

def isSubtree(root, subRoot):
    if not subRoot:
            return True 
    if not root:
            return False 
        
    if isSameTree(root,subRoot):
            return True 
        
    return isSubtree(root.left,subRoot) or isSubtree(root.right,subRoot) 
        
    
        