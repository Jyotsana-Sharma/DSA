# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:

        level_node_dict = {}

        def dfs(node,level,level_node_dict):
            if node is None:
                return 
            
            if len(level_node_dict.values())==level:
                level_node_dict[level]=node.val
            
            dfs(node.left,level+1,level_node_dict)
            dfs(node.right,level+1,level_node_dict)
        dfs(root,0,level_node_dict)
        max_level = max(list(level_node_dict.keys()))
        return level_node_dict[max_level]


## easy version 
from collections import deque
class Solution:
    def findBottomLeftValue(self, root):
        q=deque([root]); node=root
        while q:
            node=q.popleft()
            if node.right: q.append(node.right)
            if node.left: q.append(node.left)
        return node.val