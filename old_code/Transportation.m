%% Transportation Problem - Dijkstra Algorithm %%

% Define the weighted graph (adjacency matrix)

%% L4 slide 28 %%
Cost_matrix = [0   inf  2    3    4    inf  inf  inf  inf  inf  inf;
                inf 0    3    2    inf  4    inf  inf  inf  inf  inf;
                2   3    0    inf  1    2    inf  inf  inf  inf  inf;
                3   2    inf  0    2    inf  3    inf  inf  inf  inf;
                4   inf  1    2    0    inf  inf  3    4    inf  inf;
                inf 4    2    inf  inf  0    inf  inf  2    3    inf;
                inf inf  inf  3    inf  inf  0    inf  inf  4    2;
                inf inf  inf  inf  3    inf  inf  0    inf  inf  inf;
                inf inf  inf  inf  4    2    inf  inf  0    inf  inf;
                inf inf  inf  inf  inf  3    4    inf  inf  0    inf;
                inf inf  inf  inf  inf  inf  2    inf  inf  inf  0];

% Source and destination nodes
sourcenode = 1;
destination_node = 11;

% Call the Dijkstra function
[total_cost, shortest_paths] = dijkstra(Cost_matrix, sourcenode);

% Display the results
disp('Shortest path:');
disp(shortest_paths(destination_node));

disp('Cost of travel:');
disp(total_cost(destination_node));
