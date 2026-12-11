import sys

# Fast I/O: read first line then rest
def solve():
    # Use sys.stdin.buffer.readline() for the first line
    line1 = sys.stdin.buffer.readline().split()
    if not line1: return
    n, m = int(line1[0]), int(line1[1])
    
    # Cheap early exits
    if n <= 1:
        print(0)
        return
    if m < n - 1:
        print(-1)
        return

    # Parse all edges
    # To optimize parsing, read all remaining input at once
    data = list(map(int, sys.stdin.buffer.read().split()))
    
    # Use __getitem__ for sorting key directly
    # edges as indices 0..m-1
    u_list = data[0::3]
    v_list = data[1::3]
    w_list = data[2::3]
    
    # Sort indices by weight
    valid_indices = list(range(m))
    valid_indices.sort(key=w_list.__getitem__)
    
    parent = list(range(n))
    size = [1] * n
    mst_weight = edges_count = 0
    
    # Process edges
    for i in valid_indices:
        u, v, w = u_list[i], v_list[i], w_list[i]
        
        # Self-loop check inside the scan
        if u == v:
            continue
            
        root_u, root_v = u, v
        while root_u != parent[root_u]: 
            parent[root_u] = parent[parent[root_u]]
            root_u = parent[root_u]
        while root_v != parent[root_v]: 
            parent[root_v] = parent[parent[root_v]]
            root_v = parent[root_v]
            
        if root_u != root_v:
            if size[root_u] < size[root_v]: root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            mst_weight += w
            edges_count += 1
            if edges_count == n - 1: break
            
    print(mst_weight if edges_count == n - 1 else -1)

if __name__ == '__main__': solve()
