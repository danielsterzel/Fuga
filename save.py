import os


def return_index(path: str) -> int:

    max_index = 0

    for dir_path, dir_names, files in os.walk(path):
        for file in files:

            stripped = file.split("_").pop().split(".")
            num = int(stripped[0])

            if max_index < num:
                max_index = num
    return max_index + 1
