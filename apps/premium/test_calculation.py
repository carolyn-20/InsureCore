from decimal import Decimal

def calculate(value, rate, deductible, risk):
    raw=Decimal(str(value))*Decimal(str(rate))*Decimal(str(risk))
    discount=min(Decimal(str(deductible))*Decimal('0.0005'),raw*Decimal('0.10'))
    return max(Decimal('100'),raw-discount).quantize(Decimal('0.01'))

def test_premium_rounding():
    assert calculate(100000,.018,5000,1)==Decimal('1797.50')

def test_minimum_premium():
    assert calculate(1000,.01,0,1)==Decimal('100.00')

def test_deductible_discount_capped():
    assert calculate(100000,.02,1000000,1)==Decimal('1800.00')
