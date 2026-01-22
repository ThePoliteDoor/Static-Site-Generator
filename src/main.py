from src.generate_page import generate_pages_recursive
from src.generate_static import copy_directory_recursive


def main():
    # Copy static → public
    copy_directory_recursive("static", "public")

    # Generate index page
    generate_pages_recursive(
        "content",
        "template.html",
        "public",
    )


if __name__ == "__main__":
    main()
