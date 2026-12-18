# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        max_depth = 0
        ans = 0

        def dfs(node, depth):
            nonlocal max_depth, ans

            if not node:
                return

            if not node.left and not node.right:
                if depth > max_depth:
                    max_depth = depth
                    ans = node.val
                elif depth == max_depth:
                    ans += node.val

            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)

        dfs(root, 0)

        return ans