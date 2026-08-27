def create_data_model():
    """Stores the distance matrix and fleet parameters."""
    data = {}
    
    # Fully defined 5x5 numeric grid (distance in meters)
    # Row 0 = Warehouse, Rows 1-4 = Delivery locations
    data['distance_matrix'] = [
        [0, 548, 776, 696, 582],    # Depot (0)
        [548, 0, 684, 308, 194],    # Location 1
        [776, 684, 0, 992, 878],    # Location 2
        [696, 308, 992, 0, 502],    # Location 3
        [582, 194, 878, 502, 0]     # Location 4
    ]
    data['num_vehicles'] = 2  # Total available trucks
    data['depot'] = 0         # Warehouse starting index
    return data

def solve_vrp_pure_python():
    """Solves the routing problem using a pure python greedy loop."""
    data = create_data_model()
    matrix = data['distance_matrix']
    num_vehicles = data['num_vehicles']
    depot = data['depot']
    
    # Track locations that still need deliveries
    unvisited = set(range(len(matrix)))
    unvisited.remove(depot)
    
    # Initialize empty journeys for each active truck
    routes = [[] for _ in range(num_vehicles)]
    
    # Loop until all packages are assigned
    current_vehicle = 0
    while unvisited:
        # Check where the active vehicle currently is
        current_node = routes[current_vehicle][-1] if routes[current_vehicle] else depot
        
        # Find the closest unvisited location
        closest_node = min(unvisited, key=lambda node: matrix[current_node][node])
        
        # Assign that stop to the current truck
        routes[current_vehicle].append(closest_node)
        unvisited.remove(closest_node)
        
        # Cycle to the next vehicle to balance the workload
        current_vehicle = (current_vehicle + 1) % num_vehicles

    # Calculate travel lengths and print clean console outputs
    total_combined_distance = 0
    print("--- OPTIMIZED ROUTE PLANNING GENERATED ---")
    
    for idx, route in enumerate(routes):
        route_dist = 0
        # Complete the loop: start at warehouse, hit targets, return to warehouse
        full_path = [depot] + route + [depot]
        
        # Calculate individual step distances
        for i in range(len(full_path) - 1):
            route_dist += matrix[full_path[i]][full_path[i+1]]
            
        total_combined_distance += route_dist
        path_string = " -> ".join(map(str, full_path))
        
        print(f"\nRoute for Delivery Truck {idx}:")
        print(f"  Path: {path_string}")
        print(f"  Distance: {route_dist} meters")
        
    print("\n==========================================")
    print(f"Total Fleet Combined Distance: {total_combined_distance} meters")

if __name__ == '__main__':
    solve_vrp_pure_python()
