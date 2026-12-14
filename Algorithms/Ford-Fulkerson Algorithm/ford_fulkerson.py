class FlowNetwork:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, capacity):
        if u not in self.graph:
            self.graph[u] = {}
        if v not in self.graph[u]:
            self.graph[u][v] = 0
        self.graph[u][v] += capacity

    def dfs(self, u, sink, flow, visited):
        if u == sink:
            return flow
        visited.add(u)
        for v in self.graph.get(u, {}):
            residual_capacity = self.graph[u][v] - self.graph.get(v, {}).get(u, 0)
            if v not in visited and residual_capacity > 0:
                min_flow = min(flow, residual_capacity)
                pushed_flow = self.dfs(v, sink, min_flow, visited)
                if pushed_flow > 0:
                    self.graph[u][v] -= pushed_flow
                    if v not in self.graph:
                        self.graph[v] = {}
                    if u not in self.graph[v]:
                        self.graph[v][u] = 0
                    self.graph[v][u] += pushed_flow
                    return pushed_flow
        return 0

    def max_flow(self, source, sink):
        total_flow = 0
        while True:
            visited = set()
            flow = self.dfs(source, sink, float('Inf'), visited)
            if flow == 0:
                break
            total_flow += flow
        return total_flow