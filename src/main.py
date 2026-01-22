import os
import shutil


def copy_directory_recursive(src, dest):
    # If destination exists, delete it first
    if os.path.exists(dest):
        shutil.rmtree(dest)

    # Create destination directory
    os.mkdir(dest)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dest_path = os.path.join(dest, item)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dest_path}")
            shutil.copy(src_path, dest_path)
        else:
            print(f"Entering directory: {src_path}")
            copy_directory_recursive(src_path, dest_path)


def main():
    copy_directory_recursive("static", "public")


if __name__ == "__main__":
    main()
