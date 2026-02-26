#queston1
def dreadthfs_stack(Grp, starting): 
    visit = set() 
    stack = [starting] 
    while stack: 
        node = stack.pop()    
        if node not in visit: 
            print(node,end=" ") 
            visit.add(node) 
            for neighbour in Grp[node]: 
                if neighbour not in visit: 
                    stack.append(neighbour) 
Grp = { 
    'A': ["B", "C"], 
    'B': ["D"], 
    'C': ["E"], 
    'D': ["G"], 
    'E':[], 
    'G':[], 
}     
print("DFS using Stack:") 
dreadthfs_stack(Grp, "A") 
# question2
class Node:
    def __init__(self, v):
        self.v = v
        self.left = None
        self.right = None
def pre(root):
    if root:
        print(root.v, end=" ")
        pre(root.left)
        pre(root.right)
def ino(root):
    if root:
        ino(root.left)
        print(root.v, end=" ")
        ino(root.right)
def post(root):
    if root:
        post(root.left)
        post(root.right)
        print(root.v, end=" ")
root = Node('A')
root.left = Node('B')
root.right = Node('C')
root.left.left = Node('D')
root.left.right = Node('E')
print("Preorder:")
pre(root)
print("\nInorder:")
ino(root)
print("\nPostorder:")
post(root)