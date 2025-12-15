class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def search(root, val):
    if not root or root.val == val:
        return root
    return search(root.left if val < root.val else root.right, val)
root = Node(4, Node(2), Node(7))
for val in [2, 5, 7]:
    result = search(root, val)