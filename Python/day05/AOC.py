import re
from itertools import product

class Microwave:
    def __init__(self, buttons, display_val):
        self.buttons = buttons
        self.display_val = display_val
        self.screen_error = False
    
    def display_check(self, value):
        return len(str(value)) > 4

    def run(self):
        for press in self.buttons:
            match press:
                case command if ( m:= re.match(r"\[(\d+)\]", command)):
                    input = m.group(1)
                    updated_val = int(str(self.display_val) + input) if self.display_val != 0 else int(input)
                    if self.display_check(updated_val):
                        self.screen_error = True
                        break
                    self.display_val = updated_val
                case command if ( m:= re.match(r"\[\*(\d+)\]", command)):
                    input = m.group(1)
                    updated_val = self.display_val * int(input)
                    if self.display_check(updated_val):
                        self.screen_error = True
                        break
                    self.display_val = updated_val
                case command if ( m:= re.match(r"\[/(\d+)\]", command)):
                    input = m.group(1)
                    self.display_val = self.display_val // int(input)
                case command if ( m:= re.match(r"\[(\d+)->(\d+)\]", command)):
                    relace_val = m.group(1)
                    new_val =  m.group(2)
                    self.display_val = int(str(self.display_val).replace(relace_val, new_val))
                case "[oct]":
                    updated_val = int(oct(self.display_val)[2:])
                    if self.display_check(updated_val):
                        self.screen_error = True
                        break
                    self.display_val = updated_val
                case "[bksp]":
                    res = str(self.display_val)[:-1]
                    self.display_val = int(res) if res else 0

def part1(input):
    buttons = input.split()
    possible_value = set()
    for press_count in range(0, 4):
        for button_sequence in product(buttons, repeat=press_count):
            microwave = Microwave(button_sequence, 0)
            microwave.run()
            possible_value.add(microwave.display_val)
    return sum(possible_value)

def part2(input):
    buttons = input.split()
    values = set()
    search = [0]
    while len(search) > 0:
        v = search.pop()
        for b in buttons:
            m = Microwave([b], v)
            m.run()
            if m.display_val in values:
                continue
            values.add(m.display_val)
            search.append(m.display_val)
    return sum(values)


def main():
    input = open("input.txt", "r").read().splitlines()[0]
    part1_ans = part1(input)
    part2_ans = part2(input)
    print(f"Part 1: {part1_ans}")
    print(f"Part 2: {part2_ans}")

if __name__ == "__main__":
    main()