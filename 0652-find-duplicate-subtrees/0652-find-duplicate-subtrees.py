# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict

class Solution:
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:
        count = defaultdict(int)
        ans = []

        def dfs(node):
            if not node:
                return "#"

            left = dfs(node.left)
            right = dfs(node.right)

            tem = f"{node.val},{left},{right}"
            count[tem] += 1

            if count[tem] == 2:
                ans.append(node)

            return tem

        dfs(root)

        return ans