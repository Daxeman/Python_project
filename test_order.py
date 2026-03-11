from order import Order

def test_calculate_total():
    order = Order("Test", 10, 3)
    assert order.calculate_total() == 30

def test_different_quantity():
    order = Order("Test", 5, 2)
    assert order.calculate_total() == 10
    
