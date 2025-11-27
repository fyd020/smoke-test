import pytest

class TestClass1:
    def test_function_1(self):
        """Test function 1"""
        print("Execute test_function_1")
        assert 1 + 1 == 2
    
    def test_function_2(self):
        """Test function 2"""
        print("Execute test_function_2")
        assert 2 * 2 == 4

class TestClass2:
    def test_another_function(self):
        """Another test function"""
        print("Execute test_another_function")
        assert "hello" == "hello"
