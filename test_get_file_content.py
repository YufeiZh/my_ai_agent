from functions.get_file_content import get_file_content

def __main__():

    print("Reading 'lorem.txt' in 'calculator' directory:")
    file_str = get_file_content("calculator", "lorem.txt")
    print(f"Length of content: {len(file_str)}")
    print(f"Last line of content: {file_str.splitlines()[-1]}")

    print("\nReading 'main.py' in 'calculator' directory:")
    print(get_file_content("calculator", "main.py"))

    print("\nReading 'pkg/calculator.py' in 'calculator' directory:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    print("\nReading '/bin/cat' in 'calculator' directory:")
    print(get_file_content("calculator", "/bin/cat"))   # Should raise error

    print("\nReading 'pkg/does_not_exist.py' in 'calculator' directory:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))   # Should raise error

if __name__ == "__main__":
    __main__()