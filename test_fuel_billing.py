
from fuel_billing import calculate_bill


def test_petrol_calculation():
    bill = calculate_bill("Petrol", 10, 100)
    assert bill["subtotal"] == 1000
    assert bill["discount"] == 0
    assert bill["total"] == 1000


def test_diesel_calculation():
    bill = calculate_bill("Diesel", 10, 90)
    assert bill["subtotal"] == 900
    assert bill["total"] == 900


def test_discount_above_2000():
    bill = calculate_bill("Petrol", 30, 100)
    assert bill["subtotal"] == 3000
    assert bill["discount"] == 150
    assert bill["total"] == 2850


def test_no_discount_at_2000():
    bill = calculate_bill("Diesel", 20, 100)
    assert bill["subtotal"] == 2000
    assert bill["discount"] == 0
    assert bill["total"] == 2000


def test_discount_just_above_2000():
    bill = calculate_bill("Petrol", 20.1, 100)
    assert bill["subtotal"] == 2010
    assert bill["discount"] == 100.5
    assert bill["total"] == 1909.5


def test_invalid_fuel_type():
    try:
        calculate_bill("CNG", 10, 100)
        assert False
    except ValueError:
        assert True
