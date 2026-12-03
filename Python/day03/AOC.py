import networkx as nx
from math import sqrt

def tree_coordinates(input):
    tree_coords = []
    for y, row in enumerate(input):
        for x, char in enumerate(row):
            if char == "#":
                tree_coords.append((x, y))
    return tree_coords

def is_inbounds(coord, width, height):
    x, y = coord
    return 0 <= x < width and 0 <= y < height

def part1(input):
    height = len(input)
    width = len(input[0])
    tree_coords = tree_coordinates(input)
    tree_squares = 0
    for tree in tree_coords:
        br_tree = tl_tree = bl_tree = tree
        steps = 0
        while True:
            steps += 1
            br_tree = (tree[0], tree[1] + steps)
            tl_tree = (tree[0] + steps, tree[1])
            bl_tree = (tree[0] + steps, tree[1] + steps)

            if br_tree in tree_coords and tl_tree in tree_coords and bl_tree in tree_coords:
                tree_squares += 1
            if not is_inbounds(br_tree, width, height) or not is_inbounds(tl_tree, width, height) or not is_inbounds(bl_tree, width, height):
                break
    return tree_squares

# slow and does repeated work, but it works :(
def part2(input):
    tree_coords = tree_coordinates(input)
    tree_squares = 0
    for t1 in tree_coords:
        for t2 in tree_coords:
            if t1 == t2:
                continue
            dr = t1[0] - t2[0]
            dc = t1[1] - t2[1]
            t3 = (t1[0] + dc, t1[1] - dr)
            t4 = (t3[0] - dr, t3[1] - dc)
            if t3 in tree_coords and t4 in tree_coords:
                tree_squares += 1
    return tree_squares // 4

def main():
    input = open("input.txt", "r").read().splitlines()
    part1_ans = part1(input)
    print(f"Part 1: {part1_ans}") 
    part2_ans = part2(input)
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()