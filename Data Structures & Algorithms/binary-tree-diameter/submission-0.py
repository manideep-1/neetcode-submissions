# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans=0
        def dfs(r):
            nonlocal ans
            if not r:
                return 0
            l=dfs(r.left)
            r=dfs(r.right)
            ans=max(ans,l+r)
            return 1+max(l,r)
        dfs(root)
        return ans
        