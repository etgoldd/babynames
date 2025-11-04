from pathlib import Path
import sys
import os


ERROR_NAME = "ERROR"


def get_popular_names(file_path: Path) -> str:
    """
    Returns the most popular pair of names in the given file

    :param file_path: The full path of the file
    :return: the pair of names, seperated by comma
    """
    with open(file_path, "r") as file:
        while (line := file.readline()) != "":
            if line[0] != "1":
                continue
            return line[2:-1]  # Getting rid of newline and the "1" at the beginning
    return f"{ERROR_NAME},{ERROR_NAME}"


def main() -> None:
    """
    Scans the files in the directory given in the command line,
    prints out the most popular name (for boys/girls seperately) in each year
    """
    if len(sys.argv) != 2:
        print("Usage: baby_names.py [csv directory]")
        sys.exit(1)
    csv_folder = Path(sys.argv[1])
    if not csv_folder.exists():
        print(f"Folder '{csv_folder}' could not be found. Exiting")
        sys.exit(1)
    dir_contents = os.listdir(csv_folder)
    print("The most popular names for each year, according to the given data, are:")
    for file in dir_contents:
        if file[:4] != "baby":
            continue
        if file[-4:] != ".csv":
            continue
        year = 0
        try:
            year = int(file[4:-4])
        except TypeError:
            continue
        names = get_popular_names(csv_folder / file).split(",")
        if names[0] == ERROR_NAME:
            print(f"Most popular name pair doesn't exist in data file: {file}!")
        print(f"{year}: {names[0]} (Boys) {names[1]} (Girls)")


if __name__ == '__main__':
    main()
