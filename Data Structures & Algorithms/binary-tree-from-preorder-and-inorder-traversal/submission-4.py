# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {v : i  for i, v in enumerate(inorder)}
        p = 0
        def build(lo, hi):
            nonlocal p
            if lo > hi:
                return None 
            val = preorder[p]
            p += 1
            node = TreeNode(val)
            mid = pos[val]
            node.left = build(lo,mid-1)
            node.right = build(mid+1, hi)
            return node
        return build(0, len(inorder)-1)
