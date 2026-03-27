from functions.get_files_content import get_file_content
from config import MAX_FILE_READ_CHARS

def test_lorem_truncates():
    content = get_file_content("calculator", "lorem.txt")
    assert content.endswith(f'[...File "lorem.txt" truncated at {MAX_FILE_READ_CHARS} characters]')
    assert len(content) > MAX_FILE_READ_CHARS
    assert len(content) <= MAX_FILE_READ_CHARS + len(f'[...File "lorem.txt" truncated at {MAX_FILE_READ_CHARS} characters]')
    assert content.startswith("Lorem ipsum")

def test_other_cases():
    out_main = get_file_content("calculator", "main.py")
    out_pkg = get_file_content("calculator", "pkg/calculator.py")
    out_outside = get_file_content("calculator", "/bin/cat")
    out_missing = get_file_content("calculator", "pkg/does_not_exist.py")

    print(out_main)
    print(out_pkg)
    print(out_outside)
    print(out_missing)

    assert out_outside == 'Error: Cannot read "/bin/cat" as it is outside the permitted working directory'
    assert out_missing == 'Error: File not found or is not a regular file: "pkg/does_not_exist.py"'
    assert isinstance(out_main, str)
    assert isinstance(out_pkg, str)

def run_manual():
    out_main = get_file_content("calculator", "main.py")
    out_pkg = get_file_content("calculator", "pkg/calculator.py")
    out_outside = get_file_content("calculator", "/bin/cat")
    out_missing = get_file_content("calculator", "pkg/does_not_exist.py")

    print(out_main)
    print(out_pkg)
    print(out_outside)
    print(out_missing)

if __name__ == "__main__":
    test_lorem_truncates()
    test_other_cases()
    run_manual()