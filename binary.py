# Define a node of the binary tree
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Binary Tree class
class BinaryTree:
    def __init__(self, root):
        self.root = Node(root)

    # Inorder Traversal (Left → Root → Right)
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)

    # Preorder Traversal (Root → Left → Right)
    def preorder(self, node):
        if node:
            print(node.data, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    # Postorder Traversal (Left → Right → Root)
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data, end=" ")

    # Height of the binary tree
    def height(self, node):
        if node is None:
            return -1   # Height of empty tree
        left_height = self.height(node.left)
        right_height = self.height(node.right)
        return max(left_height, right_height) + 1

# Create the binary tree
tree = BinaryTree('A')

tree.root.left = Node('B')
tree.root.right = Node('C')

tree.root.left.left = Node('D')
tree.root.left.right = Node('E')

tree.root.right.right = Node('F')

# Perform traversals
print("Inorder Traversal:")
tree.inorder(tree.root)

print("\nPreorder Traversal:")
tree.preorder(tree.root)

print("\nPostorder Traversal:")
tree.postorder(tree.root)

#calculate height
print("\nHeight of the Tree:", tree.height(tree.root))
