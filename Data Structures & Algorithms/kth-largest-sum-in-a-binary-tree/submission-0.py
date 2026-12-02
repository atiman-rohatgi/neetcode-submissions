# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        """
        - min nodes are 2, k can be equal to number of nodes, but k denotes the level, so -1 if not
        - bfs, creating sums and appending them in result
        - sort the result and return the kth element starting index 1
        - complexity
            - time = O(nlogn)
            - space = O(n)
        """

        #set things up
        res = []
        queue = deque([root])

        #main bfs
        while len(queue) > 0:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(sum(level))

        #sort and return
        res.sort(reverse=True)
        if k > len(res):
            return -1
        else:
            return res[k-1]
        