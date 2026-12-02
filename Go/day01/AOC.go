package main

import (
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
)

func sortIdsByCount(ids []string) []int {
	counter := make(map[int]int)
	for _, id := range ids {
		num, _ := strconv.Atoi(id)
		counter[num]++
	}

	keys := make([]int, 0, len(counter))
	for k := range counter {
		keys = append(keys, k)
	}

	// sort the keys by their values in descending order
	sort.Slice(keys, func(i, j int) bool {
		return counter[keys[i]] > counter[keys[j]]
	})

	return keys
}

func part1(input []string) int {
	prod := 1
	for _, k := range sortIdsByCount(input)[:3] {
		prod *= k
	}
	return prod
}

func part2(input []string) int {
	ids := sortIdsByCount(input)
	prod := 1
	for _, k := range ids[len(ids)-3:] {
		prod *= k
	}
	return prod
}

func main() {
	input, err := os.ReadFile("input.txt")
	if err != nil {
		fmt.Print("Error reading file\n")
		panic(err)
	}

	lines := strings.Split(string(input), "\n")
	part1_ans := part1(lines)
	fmt.Printf("Part 1: %d\n", part1_ans)

	part2_ans := part2(lines)
	fmt.Printf("Part 2: %d\n", part2_ans)
}
