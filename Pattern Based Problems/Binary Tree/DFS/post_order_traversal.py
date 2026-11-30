# Post Order Traversal of Binary Tree
"""
Given the root of a binary tree, return the postorder traversal of its nodes' values.

Example 1:
Input: root = [1,null,2,3]
Output: [3,2,1]

Example 2:
Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]
Output: [4,6,7,5,2,9,8,3,1]

Example 3:
Input: root = []
Output: []

Example 4:
Input: root = [1]
Output: [1]

Constraints:
The number of the nodes in the tree is in the range [0, 100].
-100 <= Node.val <= 100

Follow up: Recursive solution is trivial, could you do it iteratively?
"""

"""
Approach: recursive function call
1. Create a helper function that takes a node and a result list as parameters.
2. If the node is None, return.
3. Recursively call the helper function on the left child of the node.
4. Recursively call the helper function on the right child of the node.
5. Append the value of the node to the result list. 
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def postorderTraversal(root):
    result = []
    
    def helper(node):
        if node is None:
            return
        helper(node.left)
        helper(node.right)
        result.append(node.val)
    
    helper(root)
    return result

if __name__ == "__main__":
    # Example usage:
    # Constructing the binary tree [1,null,2,3]
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)

    print(postorderTraversal(root))  # Output: [3, 2, 1]