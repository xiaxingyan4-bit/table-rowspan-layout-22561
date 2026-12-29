def solve(x):
    """Bug: zero spans collapse; checking just the anchor allows overlaps."""
    width, groups = x
    result = []
    for group in groups:
        end = [0] * width
        for r, row in enumerate(group):
            cursor = 0
            for h, w in row:
                col = cursor
                while col < width and end[col] > r:
                    col += 1
                if col + w > width:
                    result.append([-1, 0])
                    continue
                height = min(h or 1, len(group) - r)
                for j in range(col, col + w):
                    end[j] = r + height
                result.append([col, height])
                cursor = col + w
    return result
