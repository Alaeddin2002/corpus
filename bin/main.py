import argparse
from utils.utils import display_collection


def main():
    parser = argparse.ArgumentParser(description="Script to interact with "
                                                 "Corpus class")
    parser.add_argument("-d", "--display", help="Display all documents in "
                                                "Corpus")
    parser.add_argument("-s", "--search", help="Search documents using filter")
    parser.add_argument("-a", "--add_doc", help="Add document with given "
                                                "contents")
    parser.add_argument("-m", "--modify_doc", help="Modify document contents")
    args = parser.parse_args()

    if args.display:
        display_collection(args.display)


if __name__ == "__main__":
    main()
