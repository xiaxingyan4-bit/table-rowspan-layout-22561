cases = [
    [6, [[[[1,1],[0,2],[2,1]], [[1,3],[1,1],[0,2]], [[1,2],[1,1],[7,1]]], [[[0,6]]]]],
    [1, []], [1,[[],[[]]]],
    [1, [[[[0,1]],[[1,1]]], [[[7,1]]]]],
    [3, [[[[1,1],[2,1]], [[1,2],[1,1]]]]],
    [5, [[[[1,1],[2,1]], [[1,2],[1,2],[1,1]]]]],
    [4, [[[[2,4]],[],[[1,4]]]]],
    [3, [[[[0,3]],[],[[1,1]]],[],[[[0,3]]]]],
    [7, [[[[1,2],[3,1]], [[1,3],[1,1]], [[9,2],[0,4]]]]],
    [9, [[[[1,3],[0,1],[1,5]], [[1,5],[1,1]]]]],
    [2, [[[[100000,1],[0,1]],[[1,1]],[]]]]
]

def oracle(x):
    width, groups = x
    out = []
    for group in groups:
        used = set()
        for y, row in enumerate(group):
            first = 0
            for h, w in row:
                bottom = min(y+h,len(group)) if h else len(group)
                for c in range(first, width-w+1):
                    slots = {(j,k) for j in range(y,bottom) for k in range(c,c+w)}
                    if used.isdisjoint(slots):
                        out.append([c,bottom-y])
                        used.update(slots)
                        first = c+w
                        break
                else:
                    out.append([-1,0])
    return out

def sample(r):
    w = r.randint(1,16)
    return [w, [[[[r.choice([0,1,1,2,3,100000]),r.randint(1,w)]
                  for _ in range(r.randrange(6))] for _ in range(r.randrange(7))]
                for _ in range(r.randint(1,4))]]

def relation(x):
    for group in x[1]:
        for y,row in enumerate(group):
            for cell in row:
                cell[0] = min(cell[0] or len(group), len(group)-y)
    return x

def mapped(y):
    return y

def scale():
    first = [[0 if i%2 else 1,1] for i in range(4096)]
    rows = [first] + [[[1,2],[1,1]] for _ in range(4000)]
    expected = [[i,4001 if i%2 else 1] for i in range(4096)]
    for _ in range(4000):
        expected.extend([[-1,0],[0,1]])
    return [4096,[rows]],expected


def mutate(x):
    for group in x[1]:
        for row in group:
            for cell in row:
                if cell[0] == 0:
                    cell[0] = 1
    return x
