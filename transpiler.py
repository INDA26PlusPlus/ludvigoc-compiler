from parser import statementTypes, Node

def transpile_node(node, indent=0):
    s = "    " * indent
    if node.type == statementTypes.DECLARATION:
        return f"{s}{node.children[0].value} = {node.children[1].value}"
    elif node.type == statementTypes.ASSIGNMENT:
        return f"{s}{node.children[0].value} = {node.children[1].value}"
    elif node.type == statementTypes.PRINTSTATEMENT:
        return f"{s}print({node.children[0].value})"
    elif node.type == statementTypes.ADDITION:
        return f"{s}{node.children[2].value} = {node.children[0].value} + {node.children[1].value}"
    elif node.type == statementTypes.LOOP:
        res = [f"{s}for _ in range({node.children[0].value}):"]
        for child in node.children[1:]:
            res.append(transpile_node(child, indent + 1))
        return "\n".join(res)
    return ""

def transpile_to_python(statements):
    return "\n".join(transpile_node(stmt) for stmt in statements)