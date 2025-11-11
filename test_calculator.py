import pytest
from Meh_thematical import add, subtract, multiply, divide

def test_add_postitive_numbers():
    assert add(5,3) == 8
    
def test_add_negative_numbers():
    assert add(-5, -3) == -8
    
def test_subtratcing_positive_numbers(): 
    assert subtract( 10, 4) == 6
    
def test_subtract_smaller_with_bigger_numbers():
    assert subtract(3, 7) == -4
    
def test_multiply_postive_numbers():
    assert multiply(4, 5) == 20
    
def test_multiply_by_zero():
    assert multiply(10, 0) == 0
    
def test_divide_positive_numbers():
    assert divide(10, 2) == 5
    
def test_divide_by_one():
    assert divide(10, 1) == 10
    
def test_divide_by_zero():
    assert divide(5, 0) is None 