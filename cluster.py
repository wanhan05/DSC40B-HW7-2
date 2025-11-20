def cluster(graph, weights, level):
    visited = set()
    clusters = []
    
    def bfs(start_node):
        cluster_nodes = set()
        queue = [start_node]
        visited.add(start_node)
        cluster_nodes.add(start_node)
        
        while queue:
            current = queue.pop(0)
            
            for neighbor in graph.neighbors(current):
                if weights(current, neighbor) >= level:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        cluster_nodes.add(neighbor)
                        queue.append(neighbor)
        
        return cluster_nodes
    
    for node in graph.nodes:
        if node not in visited:
            cluster_nodes = bfs(node)
            clusters.append(frozenset(cluster_nodes))
    
    return frozenset(clusters)
