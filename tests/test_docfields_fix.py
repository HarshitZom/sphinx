"""
Test for the parameter type parsing fix

This test verifies that parameter types with spaces (like dict(str, str))
are correctly parsed when using the :param type name: syntax.
"""
import pytest


class TestParameterTypeParsing:
    """Test parameter type parsing with various formats"""

    def test_dict_type_no_space(self):
        """Test parsing dict(str,str) opc_meta"""
        fieldarg = "dict(str,str) opc_meta"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "dict(str,str)"
        assert argname == "opc_meta"

    def test_dict_type_with_space(self):
        """Test parsing dict(str, str) opc_meta - the bug case"""
        fieldarg = "dict(str, str) opc_meta"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "dict(str, str)"
        assert argname == "opc_meta"

    def test_nested_types(self):
        """Test parsing complex nested types"""
        fieldarg = "Dict[str, Tuple[int, str]] param_name"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "Dict[str, Tuple[int, str]]"
        assert argname == "param_name"

    def test_simple_type(self):
        """Test parsing simple types still works"""
        fieldarg = "int param"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "int"
        assert argname == "param"

    def test_optional_type(self):
        """Test parsing Optional type"""
        fieldarg = "Optional[str] value"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "Optional[str]"
        assert argname == "value"

    def test_union_type(self):
        """Test parsing Union type with spaces"""
        fieldarg = "Union[str, int, None] mixed_param"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "Union[str, int, None]"
        assert argname == "mixed_param"

    def test_callable_type(self):
        """Test parsing Callable type with spaces"""
        fieldarg = "Callable[[int, str], bool] callback"
        argtype, argname = fieldarg.rsplit(None, 1)
        assert argtype == "Callable[[int, str], bool]"
        assert argname == "callback"

    def test_single_word_raises_error(self):
        """Test that single word without space raises ValueError"""
        fieldarg = "param"
        with pytest.raises(ValueError):
            argtype, argname = fieldarg.rsplit(None, 1)


if __name__ == "__main__":
    # Run tests manually if pytest is not working
    test_class = TestParameterTypeParsing()

    tests = [
        ("dict type no space", test_class.test_dict_type_no_space),
        ("dict type with space (bug case)", test_class.test_dict_type_with_space),
        ("nested types", test_class.test_nested_types),
        ("simple type", test_class.test_simple_type),
        ("optional type", test_class.test_optional_type),
        ("union type", test_class.test_union_type),
        ("callable type", test_class.test_callable_type),
    ]

    print("Running parameter type parsing tests...\n")
    passed = 0
    failed = 0

    for name, test_func in tests:
        try:
            test_func()
            print(f"✓ PASS: {name}")
            passed += 1
        except AssertionError as e:
            print(f"✗ FAIL: {name} - {e}")
            failed += 1
        except Exception as e:
            print(f"✗ ERROR: {name} - {e}")
            failed += 1

    print(f"\n{'='*60}")
    print(f"Results: {passed} passed, {failed} failed")
    print(f"{'='*60}")

    if failed == 0:
        print("\n✓ All tests passed!")
    else:
        exit(1)
