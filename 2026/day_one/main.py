#!/usr/bin/python3
import sys


def main(file_path: str) -> None:
    freq: dict[int, int] = {}

    # Populate the map
    with open(file_path, "r") as fp:
        for line in fp:
            val: int = int(line)
            if val in freq:
                freq[val] += 1
            else:
                freq[val] = 1

    # Sort the map and take the first 3 items
    sorted_freq: list[tuple[int,int]] = sorted(freq.items(), key=lambda item: item[1], reverse=True)
    print(sorted_freq[0][0] * sorted_freq[1][0] * sorted_freq[2][0])


if __name__ == "__main__":
    if (len(sys.argv) != 2):
        print("USAGE ./main.py <file_path>")
        exit(1)
    main(sys.argv[1])

