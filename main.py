from calculator import add, multiply
from messages import welcome


def main():
    welcome()

    print(add(5, 3))
    print(multiply(5, 3))


if __name__ == "__main__":
    main()