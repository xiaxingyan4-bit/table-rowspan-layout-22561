free = {0,4,5}
def fits(w):
    return [i for i in range(7-w) if set(range(i,i+w)) <= free]
print(fits(3),fits(1))
