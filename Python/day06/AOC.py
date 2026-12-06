import networkx as nx

def create_graph(input):
    graph = nx.Graph()
    for connections in input:
        light, ids = connections.split("-")
        for l in ids.split(","):
            graph.add_edge(light, l)
    return graph

def part1(input):
    grid = create_graph(input)
    return int(nx.center(grid)[0])


def points_at_distance(origin, distance):
    x, y = origin
    return {
        (x + dx, y + dy)
        for dx in range(-distance, distance + 1)
        for dy in (distance - abs(dx), abs(dx) - distance)
    }


def positions_matching_distances(distances, known_positions):
    return set.intersection(*(
        points_at_distance(coordinate, distances[node])
        for node, coordinate in known_positions.items()
    ))


def part2(input, test=False):
    grid = create_graph(input)
    anchors = {"1": (47,30), "2": (29,59), "3": (56,35)}
    target = "2026"
    if test:
        anchors, target = {"1": (11,20), "2": (10,22), "3": (12,20)}, "7"

    possible_points = positions_matching_distances(
        nx.single_source_shortest_path_length(grid, target), anchors
    )
    for corner, degree in grid.degree():
        if degree == 2:
            distances = nx.single_source_shortest_path_length(grid, corner)
            possible_points = {
                point for point in possible_points
                if positions_matching_distances(
                    distances, {**anchors, target: point}
                )
            }
    return possible_points.pop()

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()