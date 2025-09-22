from src.calculator import fun1, fun2, fun3, fun4


def test_fun1_adds_numbers():
    assert fun1(2, 3) == 5


def test_fun2_subtracts_numbers():
    assert fun2(5, 3) == 2


def test_fun3_multiplies_numbers():
    assert fun3(4, 3) == 12


def test_fun4_combines_results():
    # fun4(x, y) = (x + y) + (x - y) + (x * y)
    assert fun4(3, 2) == (3 + 2) + (3 - 2) + (3 * 2)
