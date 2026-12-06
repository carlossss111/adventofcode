#!/usr/bin/python3
import sys


class Vec2:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    x: int
    y: int


def is_square(arr: list[list[str]], curr_pos: Vec2,  move: Vec2, target_distance: int) -> bool:

    # Failure case, missing a vertex
    if arr[curr_pos.x][curr_pos.y] == '.':
        return False

    # Move
    curr_pos.x += move.x
    curr_pos.y += move.y

    # Base case, we have down, right and up so we are a square
    if move.x < 0: # left
        return True

    # Step case, we have reached another vertex so we need to rotate and go again
    if move.y > 0:   # gone down, now go right
        move.x = target_distance
        move.y = 0
        return is_square(arr, curr_pos, move, target_distance)
    elif move.x > 0: # gone right, now go up
        move.x = 0
        move.y = -target_distance
        return is_square(arr, curr_pos, move, target_distance)
    elif move.y < 0: # gone up, now go left
        move.x = -target_distance
        move.y = 0
        return is_square(arr, curr_pos, move, target_distance)
    else: exit(1)


def count_squares_from_vertex(arr, vertex_pos: Vec2) -> int:
    squares: int = 0
    distance: int = 0

    for j in range(vertex_pos.y + 1, len(arr[0])):
        distance += 1
        if vertex_pos.x + distance >= len(arr):
            break
        if is_square(arr, Vec2(vertex_pos.x, j), Vec2(distance, 0), distance):
            squares += 1

    return squares

    
def main(file_path: str) -> None:
    arr : list[list[str]] = []
    squares : int = 0

    # Populate 2D array
    with open(file_path, "r") as fp:
        for line_i, line_str in enumerate(fp):
            arr.append([])
            for char in line_str:
                if char == '\n': continue
                arr[line_i].append(char)

    for x in range(len(arr)):
        for y in range(len(arr[x])):
            if arr[x][y] == '#':
                squares += count_squares_from_vertex(arr, Vec2(x,y))

    print(squares)

    
if __name__ == "__main__":
    if (len(sys.argv) != 2):
        print("USAGE ./main.py <file_path>")
        exit(1)
    main(sys.argv[1])

