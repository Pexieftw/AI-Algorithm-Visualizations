def getParent(node):
    p = node
    while p.parent != None:
        p = p.parent
    return p