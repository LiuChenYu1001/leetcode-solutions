# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        q = deque([root])
        ans = []
        level = 0

        while q:
            tem = []

            for _ in range(len(q)):
                node = q.popleft()
                tem.append(node)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            if level % 2 == 1:
                vals = [node.val for node in tem[::-1]]
            
                for node, val in zip(tem, vals):
                    node.val = val

            level += 1

        return root