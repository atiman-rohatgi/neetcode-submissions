# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        """
        - insert into a BST
        - val is not in the tree before, and tree can be empty, val can be -ve or +ve
        - all vals unique
        - we can start from the root node and compare
            - go either left or right, each time before going a level deep check the node
            - if there is no node, then add the val and stop
        - edge is if null tree, then return the val as node
        - complexity    
            - time = O(n)
            - space = O(1)
        """
    
        #edge
        if not root:
            return TreeNode(val)
        
        #set things up
        curr = root

        #main loop
        while curr:
            #less, left 
            if val < curr.val:
                if curr.left is None:
                    curr.left = TreeNode(val)
                    break
                else:
                    curr = curr.left
            #more, right
            elif val > curr.val:
                if curr.right is None:
                    curr.right = TreeNode(val)
                    break
                else:
                    curr = curr.right
        
        #return
        return root





