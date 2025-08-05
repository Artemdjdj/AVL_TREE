






"""This project can be usefult for people who want to see how to implement AVL tree in python using recurive methology"""

class Node:
    def __init__(self, data):
        self.data = data
        self.right  = None
        self.left = None
        self.height = 1

def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)

def update_height(node):
    if node:
        node.height = max(get_height(node.left), get_height(node.right))+1


def left_rotation(p):
    q = p.right
    T2 = q.left


    p.right = T2
    q.left = p

    update_height(p)
    update_height(q)
    return q
def right_rotation(q):
    p = q.left
    T2 = p.right


    q.left = T2
    p.right = q

    update_height(q)
    update_height(p)
    return p

def balance_factor(node):
    if not node:
        return node
    update_height(node)
    balance = get_balance(node)

    if balance> 1:
        if get_balance(node.left)<0:
            node.left = left_rotation(node.left)
        return right_rotation(node)
    if balance < -1:
        if get_balance(node.right)> 0:
            node.right = right_rotation(node.right)
        return left_rotation(node)

    return node

def print_tree(node, prefix="", is_left=False):
    if not node:
        return

    print(prefix, end="")
    type_of_tree = ("├──" if is_left else "└──")
    print(type_of_tree, end="")
    print(node.data, end="\n")


    print_tree(node.left, prefix+("|   " if is_left else "    "), True)
    print_tree(node.right, prefix+("|   " if is_left else "    "), False)


def insert_node(node, data):
    insertion_node = Node(data)
    if not node:
        node = insertion_node
        return balance_factor(node)
    current = node
    if data > current.data:
        current.right = insert_node(current.right, data)
    elif data < current.data:
        current.left = insert_node(current.left, data)
    else:
        return balance_factor(current)
    return balance_factor(current)

def find_min(node):
    if not node:
        return node
    current = node
    while current.left:
        current = current.left
    return current


def delete_node(node, data):
    if not node:
        return node
    current = node
    if data > current.data:
        current.right = delete_node(current.right, data)
    elif data < current.data:
        current.left = delete_node(current.left, data)
    else:
        if not current.left:
            return balance_factor(current.right)
        elif not current.right:
            return balance_factor(current.left)
        else:
            temp_node = find_min(current.right)
            current.data= temp_node.data
            current.right =  delete_node(current.right, temp_node.data)

    return balance_factor(current)

def main():
    root = None

    # Constructing tree given in the above figure
    root = insert_node(root, 10)
    root = insert_node(root, 20)
    root = insert_node(root, 30)
    root = insert_node(root, 40)
    root = insert_node(root, 50)
    root = insert_node(root, 25)
    print_tree(root)

    print()

    delete_node(root,20)
    print_tree(root)

if __name__ == "__main__":
    main()