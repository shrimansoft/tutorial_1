function [distances, paths] = dijkstra(graph, start)
    num_nodes = size(graph, 1);
    distances = inf(1, num_nodes);
    distances(start) = 0;
    previous_nodes = zeros(1, num_nodes); % Parent nodes initialization
    paths = cell(1, num_nodes);           % Paths from start to each node, creates cells which can store variable length arrays

    unvisited = 1:num_nodes;              % unvisited nodes

    while ~isempty(unvisited)
        [~, min_index] = min(distances(unvisited));   % Getting the node with least distance
        smallest_node = unvisited(min_index);         

        unvisited(min_index) = [];                    % Remove the node from the unvisited nodes

        for neighbor_node = unvisited 
            ??? % From smallest_node how to get the distance to neighbour node

            if calculated_distance < distances(neighbor_node)
                ??? %Update equation if the calculated distance is less than assumed distance
            end
        end
    end

    for node = 1:num_nodes
        path = [];
        current_node = node;
        
        while current_node ~= 0
            path = [current_node, path];
            current_node = previous_nodes(current_node);
        end
        
        paths{node} = path;
    end
end


