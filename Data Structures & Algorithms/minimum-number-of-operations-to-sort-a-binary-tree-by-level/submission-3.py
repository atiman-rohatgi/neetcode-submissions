# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        """
        - atleast 1 node, and all distint and swaps dont need to be adjacent bur same depth tho.
        - for a tree to be binary, the order of vals at each level should be increasing
        - so trick is to speprate the levels and then find min ops to make it increasing
        - and return the min number of swaps summed after each level using BFS
        - create a target map using .sort and a position dict, and whenver !=, then swap += 1 and swap the values.
        - if len(level) <= 1, then skip the position dict
        - complexity
            - time = O(nlogn)
            - space = O(n)
        """

        #set things up
        queue = deque([root])
        swaps = 0

        #main bfs
        while len(queue) > 0:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            #if single node
            if len(level) <= 1:
                continue

            #getting a target map and swaps
            target = sorted(level) #correct positions
            pos = {val:i for i, val in enumerate(level)} #current positions

            for i in range(len(level)):
                if level[i] != target[i]: #swap is needed
                    swaps += 1
                    swap_idx = pos[target[i]] #correct index to be swapped with
                    pos[level[i]] = swap_idx
                    pos[target[i]] = i
                    #swap the vals
                    level[i], level[swap_idx] = level[swap_idx], level[i]
            
        #main return
        return swaps

        