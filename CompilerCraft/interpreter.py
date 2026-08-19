from parser import parse, Node

def evaluate(source):
    env = {}
    def ev(n):
        if n.kind == "Number": return n.value
        if n.kind == "Identifier":
            if n.value not in env: raise NameError(n.value)
            return env[n.value]
        if n.kind == "Binary":
            a,b=ev(n.children[0]),ev(n.children[1]); return {"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,"/":lambda:a/b}[n.value]()
    for stmt in parse(source).children:
        if stmt.kind == "Declaration": env[stmt.value] = ev(stmt.children[1])
        elif stmt.kind == "ExpressionStatement": ev(stmt.children[0])
        elif stmt.kind == "Return": return ev(stmt.children[0])
    return None
