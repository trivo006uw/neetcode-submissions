# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(soFar, root):
            if not root:
                return 0
            res = 0
            if soFar <= root.val:
                res += 1
                soFar = max(soFar, root.val)
            
            res += dfs(soFar, root.left)
            res += dfs(soFar, root.right)

            return res
            
        return dfs(root.val, root)

