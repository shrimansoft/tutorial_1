% Define the graph as an adjacency matrix

% Refer Lecture 4 slides pg 4 for the Flow graph
flow_graph = [0, 2, 3, 0, 0, 0;
              0, 0, 0, 3, 1, 0;
              0, 0, 0, 1, 1, 0;
              0, 0, 0, 0, 0, 2;
              0, 0, 0, 0, 0, 3;
              0, 0, 0, 0, 0, 0];

% Create a Graph object
g = FlowGraph(flow_graph);

% Set the source and sink
source = 0;
sink = 5;

% Call the Ford-Fulkerson function and display the result
fprintf('The maximum possible flow is %d\n', g.FordFulkerson(source, sink));