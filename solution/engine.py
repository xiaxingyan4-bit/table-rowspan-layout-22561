def solve(x):
    """Build valid right endpoints from the binary digits of the span."""
    columns, groups = x
    answer = []
    for rows in groups:
        available = (1 << columns) - 1
        releases = [0] * (len(rows) + 1)
        for i, row in enumerate(rows):
            available |= releases[i]
            pos = 0
            for height, width in row:
                free = available & (-1 << pos)
                ends = free
                size = 1
                for digit in bin(width)[3:]:
                    # Combine adjacent runs, then append a column if needed.
                    ends &= ends << size
                    size *= 2
                    if digit == "1":
                        ends = (ends << 1) & free
                        size += 1
                if not ends:
                    answer.append([-1, 0])
                    continue
                pos = (ends & -ends).bit_length()
                left = pos - width
                span = min(height or len(rows), len(rows) - i)
                bits = (1 << pos) - (1 << left)
                # No two live rectangles own any of these same bits.
                available ^= bits
                releases[i + span] |= bits
                answer.append([left, span])
    return answer
