# Ford-Fulkerson Algorithm

## Introduction
The Ford-Fulkerson algorithm is a method for computing the maximum flow in a flow network. It uses augmenting paths to increase the flow until no more augmenting paths can be found. This implementation uses Depth-First Search (DFS) to find these paths, which is a variation of the classic Ford-Fulkerson method.

## Usage

network = FlowNetwork()
network.add_edge('A', 'B', 10)
network.add_edge('A', 'C', 5)
network.add_edge('B', 'C', 15)
network.add_edge('B', 'D', 10)
network.add_edge('C', 'D', 10)
max_flow_value = network.max_flow('A', 'D')


## Detailed Explanation
The `FlowNetwork` class allows you to create a flow network by adding directed edges with specified capacities. The `max_flow` method computes the maximum flow from a source node to a sink node. It repeatedly finds augmenting paths using DFS and updates the flow in the network until no more paths can be found. The residual capacities are maintained to track available flow.

## Complexity Analysis
- **Time Complexity:** The time complexity of the Ford-Fulkerson algorithm using DFS is O(E * F), where E is the number of edges and F is the maximum flow in the network. In the worst case, the algorithm may need to traverse all edges for each unit of flow.
- **Space Complexity:** The space complexity is O(V + E) due to the storage of the graph and the visited set, where V is the number of vertices.