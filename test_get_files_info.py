from functions.get_files_info import get_files_info

def run_tests():
    # Test 1: Current directory (relative to working_directory)
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()

    # Test 2: Subdirectory
    print('get_files_info("calculator", "pkg"):')
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # Test 3: Absolute path trying to escape (simulate an attack)
    print('get_files_info("calculator", "/bin"):')
    print("Result for '/bin' directory:")
    print("    " + get_files_info("calculator", "/bin"))
    print()

    # Test 4: Relative path trying to escape (simulate an attack)
    print('get_files_info("calculator", "../"):')
    print("Result for '../' directory:")
    print("    " + get_files_info("calculator", "../"))
    print()

if __name__ == "__main__":
    run_tests()