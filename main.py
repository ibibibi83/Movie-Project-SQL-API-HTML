from utils.movies import print_menu, user_input

def main():
    """
    This is the main function where the nested structure is stored and all the functions are being implemented.
    """

    # An infinite loop to ensure the always prompting logic of command line interface (CLI).
    while True:
        print_menu()
        user_input()


if __name__ == "__main__":
    main()