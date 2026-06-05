import os
import logging

# Logging Configuration
logging.basicConfig(
    filename="operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def rename_files(folder_path):

    try:
        files = os.listdir(folder_path)

        for index, file in enumerate(files):

            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):

                extension = os.path.splitext(file)[1]

                new_name = f"file_{index+1}{extension}"

                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)

                print(f"Renamed: {file} -> {new_name}")

                logging.info(
                    f"Renamed {file} to {new_name}"
                )

    except Exception as e:

        print("Error:", e)

        logging.error(str(e))


def sort_files(folder_path):

    try:

        files = os.listdir(folder_path)

        files.sort()

        print("\nSorted Files:")

        for file in files:
            print(file)

        logging.info("Files sorted successfully")

    except Exception as e:

        print("Error:", e)

        logging.error(str(e))


def main():

    print("\nPython Automation Script")

    folder = input("Enter Folder Path: ")

    print("\n1. Rename Files")
    print("2. Sort Files")

    choice = input("Enter Choice: ")

    if choice == "1":
        rename_files(folder)

    elif choice == "2":
        sort_files(folder)

    else:
        print("Invalid Choice")


if __name__ == "__main__":
    main()