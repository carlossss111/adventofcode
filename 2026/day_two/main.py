#!/usr/bin/python3
import sys


waypoint_str = "roygbv"
waypoint_i = 0


def travel(next_colour: str) -> int:
    distance_travelled: int = 0
    global waypoint_str
    global waypoint_i

    # Continue moving until encountering the next colour (or move atleast once)
    while (distance_travelled == 0 or waypoint_str[waypoint_i] != next_colour):
        distance_travelled += 1
        waypoint_i += 1
        if waypoint_i >= len(waypoint_str):
            waypoint_i = 0

    return distance_travelled

    
def main(file_path: str) -> None:
    total_distance: int = 0

    with open(file_path, "r") as fp:
        next_colour: str = fp.read(1)

        while next_colour and next_colour != '\n':
            total_distance += travel(next_colour)
            next_colour: str = fp.read(1)

    print(total_distance)


if __name__ == "__main__":
    if (len(sys.argv) != 2):
        print("USAGE ./main.py <file_path>")
        exit(1)
    main(sys.argv[1])

