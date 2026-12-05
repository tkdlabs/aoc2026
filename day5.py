# Operations

def enter_digit(dig):
    return lambda x: x*10+int(dig)

def multiply(m):
    return lambda x: x*int(m)

def divide(m):
    return lambda x: int(x/int(m))

def replace(a, b):
    return lambda x: int(str(x).replace(a, b))

def octal():
    return lambda x: int(oct(x)[2:])

def backspace():
    return lambda x: int(x/10)

def p2check(fn):
    return lambda x: x if fn(x) > 9999 else fn(x)

# Parsing

def parse(seg):
    if len(seg) < 3:
        raise Error()
    if len(seg) == 3 and str.isdigit(seg[1]):
        return [enter_digit(seg[1]), seg]
    if seg[1] == '*':
        return [multiply(seg[2]), seg]
    if seg[1] == '/':
        return [divide(seg[2]), seg]
    if seg == '[oct]':
        return [octal(), seg]
    if seg == '[bksp]':
        return [backspace(), seg]
    if seg[2] == '-' and seg[3] == '>':
        return [replace(seg[1], seg[4]), seg]
    raise Error(f"Invalid segment: {seg}")

def dfs(path, ops, routes, depth):
    # path - route list + last elem is the curent value
    routes[path[-1]] = path[:-1]
    if depth == 0:
        return
    for n in ops:
        dfs(path[:-1] + [n[1]] + [n[0](path[-1])], ops, routes, depth-1)

def bfs(vals, ops):
    new_vals = set()
    for val in vals:
        for n in ops:
          new_vals.add(n[0](val))
    if new_vals == vals:
        return vals
    return bfs(new_vals, ops)

with open("day5p1.txt", "r", encoding='utf-8') as file:
    for line in file:
        ops = []
        for seg in line.strip().split(" "):
            ops.append(parse(seg))
        routes = {}
        dfs([0], ops, routes, 3)
        print(f"{sum(routes.keys())}")
        #print(f"{routes}")

        # part 2
        ops2 = [[p2check(o[0]), o[1]] for o in ops]
        print(f"{sum(bfs({0}, ops2))}")
