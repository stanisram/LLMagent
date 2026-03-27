from functions.run_python_file import run_python_file


def test_run_python_file_cases():
    out1 = run_python_file("calculator", "main.py")
    out2 = run_python_file("calculator", "main.py", ["3 + 5"])
    out3 = run_python_file("calculator", "tests.py")
    out4 = run_python_file("calculator", "../main.py")
    out5 = run_python_file("calculator", "nonexistent.py")
    out6 = run_python_file("calculator", "lorem.txt")

    print(out1)
    print(out2)
    print(out3)
    print(out4)
    print(out5)
    print(out6)

    assert "Usage:" in out1
    assert "STDOUT:" in out2 or "Process exited with code" in out2
    assert "STDOUT:" in out3 or "Process exited with code" in out3
    assert out4 == 'Error: Cannot execute "../main.py" as it is outside the permitted working directory'
    assert out5 == 'Error: "nonexistent.py" does not exist or is not a regular file'
    assert out6 == 'Error: "lorem.txt" is not a Python file'


def run_manual():
    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print(run_python_file("calculator", "tests.py"))
    print(run_python_file("calculator", "../main.py"))
    print(run_python_file("calculator", "nonexistent.py"))
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    run_manual()