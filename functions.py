def add(a,b):
    if a is None and b is None:
        raise ValueError("Both arhuments must be provided")
    return a + b

def subtract(a,b):
    return a - b

def test_add():
    result = add(2,3)
    assert result == 5

def test_add():
    result = subtract(5,3)
    assert result == 2

