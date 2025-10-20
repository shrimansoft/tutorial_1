classdef FlowGraph
    properties
        graph; % Residual graph
        rows;   % Number of vertices
    end
    
    methods
        % Initializing the graph inside the class
        function obj = FlowGraph(graph)
            obj.graph = graph;
            obj.rows = size(graph, 1);
        end
        
        % Function to perform BFS and check for a path from source to sink
        function [found, parent] = BFS(obj, s, t)
            parent = -1 * ones(1, obj.rows); % To store the path, by storing parent node for each node
            visited = false(1, obj.rows);    % Initialize all nodes as unvisited
            
            % Create a queue for BFS
            queue = [];
            queue(end+1) = s;  % Add the source node
            visited(s+1) = true; % Initialize the source node as visited 
            
            % BFS Loop
            while ~isempty(queue)
                u = queue(1); % Dequeue front element
                queue(1) = []; % Remove from the queue
                
                % Loop through all vertices connected to u
                for ind = 1:obj.rows
                    if ~visited(ind) && ???    %% What should be the condition for finding a feasible path %%
                        queue(end+1) = ind-1; % Enqueue the node
                        visited(ind) = true;  % Mark it visited
                        ???      % We need to keep track of the parent nodes
                        
                        % If we reach the sink, return true
                        if ind-1 == t
                            found = true;
                            return;
                        end
                    end
                end
            end
            
            % If BFS is complete without finding sink, return false
            found = false;
        end
        
        % Ford-Fulkerson algorithm to calculate maximum flow
        function max_flow = FordFulkerson(obj, source, sink)
            parent = -1 * ones(1, obj.rows); % To store augmenting path
            max_flow = 0; % Initialize flow to 0
            
            % Augment the flow while there is a path from source to sink
            while true
                [found, parent] = obj.BFS(source, sink);
                if ~found
                    break; % No more augmenting path, exit loop
                end
                
                % Find the maximum flow through the path found by BFS
                path_flow = Inf;
                s = sink;
                while s ~= source
                    path_flow = min(path_flow, obj.graph(parent(s+1)+1, s+1));
                    s = parent(s+1);
                end
                
                % Update residual capacities of the edges and reverse edges
                v = sink;
                while v ~= source
                    u = parent(v+1);
                    obj.graph(u+1, v+1) = obj.graph(u+1, v+1) - path_flow;
                    ???   %% We have to update reverse edge as well %%
                    ???  % Update equation for checking next flow edge
                end
                
                % Add path flow to the overall flow
                max_flow = max_flow + path_flow;
            end
        end
    end
end


