# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def checkTree(self, root: Optional[TreeNode]) -> bool:
        if root is not None:
            return root.val == root.left.val + root.right.val
        else:
            return False

print(Solution().checkTree(TreeNode(10, TreeNode(4), TreeNode(6))))