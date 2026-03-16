"""
700. Search in a Binary Search Tree
https://leetcode.com/problems/search-in-a-binary-search-tree/
Difficulty: Easy
Status: Solved
Date: 2026-03-15

Pattern: Binary Tree Recursion / BST Search
Time: O(h) where h = height (O(log n) balanced, O(n) worst)
Space: O(h) recursion stack (recursive), O(1) iterative
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# ---- RECURSIVE VERSION ----
class Solution:
      def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
                # base cases
                if root is None:
                              return None
                          if root.val == val:
                                        return root

                # recursive case
                if val < root.val:
                              return self.searchBST(root.left, val)
else:
            return self.searchBST(root.right, val)


# ---- ITERATIVE VERSION ----
class SolutionIterative:
      def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
                # set current node to be root node
                curr = root

          while curr and curr.val != val:
                        if val < curr.val:
                                          curr = curr.left
else:
                curr = curr.right
          return curr
