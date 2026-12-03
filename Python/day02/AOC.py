def part1(input):
    rainbow = ["r", "o", "y", "g", "b", "v"]
    pos = total_steps = 0
    for color in input:
        color_index = rainbow.index(color)
        total_steps += (color_index - pos) % len(rainbow) or len(rainbow)
        pos = color_index
    return total_steps

# The optimal order to get the most steps is to sort input as "rvbgyo"
def part2(input):
    optimal_order = {'r': 1, 'v': 2, 'b': 3, 'g': 4, 'y': 5, 'o': 6}
    optimized_prog = ''.join(sorted(input, key=lambda x: optimal_order[x]))
    return part1(optimized_prog)

def main():
    input = open("input.txt", "r").read().splitlines()[0]
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()