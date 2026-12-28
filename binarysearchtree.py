class Node:
    def __init__(self, key):
        self.val = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.val:
            root.left = self.insert(root.left, key)
        elif key > root.val:
            root.right = self.insert(root.right, key)
        return root

    def search(self, root, key):
        if root is None or root.val == key:
            return root is not None
        if key < root.val:
            return self.search(root.left, key)
        return self.search(root.right, key)

    def _min_node(self, node):
        while node.left:
            node = node.left
        return node

    def delete(self, root, key):
        if root is None:
            return None
        if key < root.val:
            root.left = self.delete(root.left, key)
        elif key > root.val:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            succ = self._min_node(root.right)
            root.val = succ.val
            root.right = self.delete(root.right, succ.val)
        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.val, end=" ")
            self.inorder(root.right)

# Example usage
bst = BST()
for val in:
    bst.root = bst.insert(bst.root, val)

print("Inorder:", end=" ")
bst.inorder(bst.root)          # Output: 20 30 40 50 60 70 80
print("\nSearch 40:", bst.search(bst.root, 40))  # Output: True

bst.root = bst.delete(bst.root, 50)
print("After deleting 50:", end=" ")
bst.inorder(bst.root)          # Output: 20 30 40 60 70 80
