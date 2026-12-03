from math_ops import add, multiply, divide
from math_ops import power

def test_add():
    assert add(2, 3) == 5

def test_multiply():
    assert multiply(4, 5) == 20

def test_divide():
    assert divide(10, 2) == 5.0

def test_divide_by_zero():
    try:
        divide(1, 0)
        assert False
    except ValueError:
        pass
        
def test_power():
    assert power(2, 3) == 8
