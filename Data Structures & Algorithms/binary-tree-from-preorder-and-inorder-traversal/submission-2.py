# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idxMap = {n: i for i, n in enumerate(inorder)}
        preIdx = 0

        def dfs(l, r):
            nonlocal preIdx
            if l > r:
                return 

            val = preorder[preIdx]
            preIdx += 1

            node = TreeNode(val)
            mid = idxMap[val]
            node.left = dfs(l, mid-1)
            node.right = dfs(mid+1, r)
            return node
        
        return dfs(0, len(inorder)-1)