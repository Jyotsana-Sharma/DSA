from collections import deque
class Node:
    def __init__(self,val):
        self.val = val 
        self.left = None 
        self.right = None 
        

class Solution:
    def goodNodes(self, root):
        cnt = 0 
        queue = deque()

        queue.append((root,-float('inf')))

        while queue:
            node,max_value = queue.popleft()
            if node.val>=max_value:
                cnt+=1
            if node.left:
                queue.append((node.left,max(max_value,node.val)))
            if node.right:
                queue.append((node.right,max(max_value,node.val)))
        return cnt
