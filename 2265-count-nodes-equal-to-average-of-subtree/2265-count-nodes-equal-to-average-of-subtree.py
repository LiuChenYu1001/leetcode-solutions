# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        self.ans = 0

        def dfs(node):
            if not node:
                return (0, 0)

            left_sum, left_num = dfs(node.left)
            right_sum, right_num = dfs(node.right)

            node_sum = left_sum + right_sum + node.val
            node_num = left_num + right_num + 1

            if node.val == node_sum // node_num:
                self.ans += 1

            return (node_sum, node_num)

        dfs(root)

        return self.ans