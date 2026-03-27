from call_function import call_function


class FakeFunctionCall:
    def __init__(self, name, args=None):
        self.name = name
        self.args = args


def run_tests():
    # 1. Known function lookup + working_directory injection
    call = FakeFunctionCall("get_files_info", {"directory": "."})
    result = call_function(call, verbose=True)
    assert result.parts, "Expected non-empty parts"
    assert result.parts[0].function_response
    assert result.parts[0].function_response.response
    assert "result" in result.parts[0].function_response.response

    # 2. Unknown function returns error
    call = FakeFunctionCall("invalid_function", {})
    result = call_function(call, verbose=False)
    assert result.parts[0].function_response.response.get("error") == "Unknown function: invalid_function"

    print("test_call_function: all tests passed")


if __name__ == "__main__":
    run_tests()
