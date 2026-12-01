"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        """
        - p and q are not same, they will both exist, all vals are unique, min nodes are 2
        - normal LCA, is recursively send the curr node val upstairs, if == p or q else none.
            - then call the root node if both left and right, else either of them.
        - for this question, we can maybe create a path set, add the path of p and move q until there is a match return the match.
        - complexity
            - time = O(n)
            - space = O(n)
        """
        
        #create the set
        path = set()

        #adding p
        curr = p
        while curr:
            path.add(curr)
            curr = curr.parent

        #comparing with q
        curr = q
        while curr not in path:
            curr = curr.parent
        
        return curr