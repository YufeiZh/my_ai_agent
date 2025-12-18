from functions.run_python_file import run_python_file

def __main__():
    print("Result of 'run_python_file(\"calculator\", \"main.py\")'")
    print(run_python_file("calculator", "main.py"))

    print("="*80)

    print("Result of 'run_python_file(\"calculator\", \"main.py\", [\"3 + 5\"])'")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("="*80)

    print("Result of 'run_python_file(\"calculator\", \"tests.py\")'")
    print(run_python_file("calculator", "tests.py"))

    print("="*80)
    print("Result of 'run_python_file(\"calculator\", \"../main.py\")'")
    print(run_python_file("calculator", "../main.py"))

    print("="*80)
    print("Result of 'run_python_file(\"calculator\", \"nonexistent.py\")'")
    print(run_python_file("calculator", "nonexistent.py"))

    print("="*80)
    print("Result of 'run_python_file(\"calculator\", \"lorem.txt\")'")
    print(run_python_file("calculator", "lorem.txt"))

    print("="*80)

if __name__ == "__main__":
    __main__()