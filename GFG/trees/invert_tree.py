class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
        
#recursive approach 
def recursive_invert_tree(root):
    if root is None:
        return None 
    
    left_tree = recursive_invert_tree(root.left)
    right_tree = recursive_invert_tree(root.right)

    root.left = left_tree
    root.right = right_tree

    return root 

#iterative approach 
def iterative_invert_tree(root):
    if root is None:
        return None 
    
    #stack for maintaining all the nodes which will get popped 
    stack = [root]
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left 
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    
    return root 

root = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)
five = Node(5)
six = Node(6)
seven = Node(7)
eight = Node(8)

root.left = two 
root.right = three 
two.left = four 
four.left = None 
four.right = None 
two.right = five 
five.right = None 

five.right = None 
three.left= six
three.right = seven 

six.right = None 

seven.right = eight 
eight.left = None 
eight.right = None 

iter_invert_res = iterative_invert_tree(root)
recrusive_invert_res = recursive_invert_tree(root)    
print(iter_invert_res.val)
print(recrusive_invert_res.val)

