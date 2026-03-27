from functions.write_file import write_file


def test_write_cases():
    out1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    out2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    out3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")

    print(out1)
    print(out2)
    print(out3)

    assert out1 == 'Successfully wrote to "lorem.txt" (26 characters written)'
    assert out2 == 'Successfully wrote to "pkg/morelorem.txt" (26 characters written)'
    assert out3 == 'Error: Cannot write to "/tmp/temp.txt" as it is outside the permitted working directory'


def run_manual():
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


if __name__ == "__main__":
    run_manual()