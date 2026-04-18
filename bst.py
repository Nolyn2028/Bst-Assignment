# ============================================
# NODE CLASS
# ============================================

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# ============================================
# BST CLASS
# ============================================

class BST:
    def __init__(self):
        self.root = None

    # --------------------------------------------------------
    # INSERT
    # --------------------------------------------------------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)

        return node


    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)


    # --------------------------------------------------------
    # FIND MIN
    # --------------------------------------------------------
    def find_min(self):
        if self.root is None:
            return None
        return self._find_min(self.root)

    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node.key


    # --------------------------------------------------------
    # FIND MAX
    # --------------------------------------------------------
    def find_max(self):
        if self.root is None:
            return None
        return self._find_max(self.root)

    def _find_max(self, node):
        while node.right is not None:
            node = node.right
        return node.key


    # --------------------------------------------------------
    # HEIGHT
    # --------------------------------------------------------
    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1  # empty tree = -1

        left_height = self._height(node.left)
        right_height = self._height(node.right)

        return 1 + max(left_height, right_height)


    # --------------------------------------------------------
    # INORDER (LNR)
    # --------------------------------------------------------
    def inorder(self):
        self._inorder(self.root)
        print()

    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(node.key, end=" ")
            self._inorder(node.right)


    # --------------------------------------------------------
    # PREORDER (NLR)
    # --------------------------------------------------------
    def preorder(self):
        self._preorder(self.root)
        print()

    def _preorder(self, node):
        if node:
            print(node.key, end=" ")
            self._preorder(node.left)
            self._preorder(node.right)


    # --------------------------------------------------------
    # POSTORDER (LRN)
    # --------------------------------------------------------
    def postorder(self):
        self._postorder(self.root)
        print()

    def _postorder(self, node):
        if node:
            self._postorder(node.left)
            self._postorder(node.right)
            print(node.key, end=" ")


    # --------------------------------------------------------
    # PRINT TREE (SIDEWAYS)
    # --------------------------------------------------------
    def print_tree(self):
        self._print_tree(self.root, 0)

    def _print_tree(self, node, depth):
        if node is not None:
            self._print_tree(node.right, depth + 1)
            print("    " * depth + str(node.key))
            self._print_tree(node.left, depth + 1)


# ============================================
# TEST / MAIN (for CTI)
# ============================================

if __name__ == "__main__":
    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80]

    for v in values:
        bst.insert(v)

    print("Inorder:")
    bst.inorder()

    print("Preorder:")
    bst.preorder()

    print("Postorder:")
    bst.postorder()

    print("Min:", bst.find_min())
    print("Max:", bst.find_max())
    print("Height:", bst.height())

    print("Search 40:", bst.search(40))
    print("Search 100:", bst.search(100))

    print("\nTree Structure:")
    bst.print_tree()