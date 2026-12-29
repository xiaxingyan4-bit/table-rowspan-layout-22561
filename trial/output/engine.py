def solve(x):
    """Return flattened slot placements, never materializing future rows."""
    width, groups = x
    out = []
    mask = (1 << width) - 1

    def starts(bits, size):
        # Two equal halves overlap at one column for odd sizes.
        if size == 1:
            return bits
        half = starts(bits, (size + 1) // 2)
        return half & (half >> (size // 2))

    for group in groups:
        expiry = {}
        occupied = 0
        for y, row in enumerate(group):
            # Active rectangles are disjoint, so clearing a batch is exact.
            occupied &= ~expiry.pop(y, 0)
            cursor = 0
            for h, w in row:
                options = starts((mask ^ occupied) >> cursor, w)
                if not options:
                    out.append([-1, 0])
                    continue
                # The lowest set bit is the earliest possible start.
                col = cursor + (options & -options).bit_length() - 1
                end = min(len(group), y + h) if h else len(group)
                taken = ((1 << w) - 1) << col
                occupied |= taken
                expiry[end] = expiry.get(end, 0) | taken
                cursor = col + w
                out.append([col, end - y])
    return out
