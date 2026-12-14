import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print("Program name: ", end="")
    print(sys.argv[0])
    if len(sys.argv) > 1:
        index = 1
        while index < len(sys.argv):
            print(sys.argv[index])
            index += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {len(sys.argv)}")
