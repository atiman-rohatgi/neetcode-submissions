# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        - the tree is a perfect BT, level starts with 0, so the odd node vals are to be reversed
        - at min, 1 node will be there
        - but return root, so the connections need to be changed
        - since we are moving level by level we will use BFS, start level = 0, every odd level we reverse the nodes.val
        - use two pointers, l and r and reverse and move inwards
        - complexity
            - time = O(n)
            - space = O(n)
        """

        #set things up
        if not root:
            return None
        
        queue = deque([root])
        level = 0

        #main bfs
        while len(queue) > 0:
            #odd level
            if level % 2 != 0:
                l, r = 0, len(queue) -1
                while l < r:
                    #queue[l] is left most node
                    #queue[r] is right most node
                    queue[l].val, queue[r].val = queue[r].val, queue[l].val
                    l += 1
                    r -= 1

            for _ in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            level += 1
        
        #return
        return root