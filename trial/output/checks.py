def verify(solve):
    """Targeted regression examples, including the failure mode."""
    # A failed wide request leaves the isolated slot at zero reusable.
    a = [[[1,1],[0,1]], [[1,2],[1,1]], [], [[1,3]]]
    assert solve([3,[a]]) == [[0,1],[1,4],[-1,0],[0,1],[-1,0]]
    assert solve([2,[[[[2,2]],[],[[1,2]]],[[[8,2]]]]]) == [[0,2],[0,1],[0,1]]
    assert solve([1,[[],[[]]]]) == []
