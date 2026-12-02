# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        - nodes can be 0, return []
        - use bfs with reverse pre order, since only the first elements in that queue are visible
        - if no right elemnt, then the first left would be considered

        - complexity
            - time = O(n)
            - space = O(n)
        """

        #edge
        if not root:
            return []

        #main bfs
        #set things up
        res = []
        queue = deque([root])

        #bfs - reverse pre order
        while len(queue) > 0:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)
            res.append(level[0])

        return res


        