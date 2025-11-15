from operations.factory import OperationFactory
import pytest
from decimal import Decimal
import operations.addition


def run_add(values):
    add = OperationFactory.create("add")
    return add.execute(values, "add").value


def test_us_format():
    assert run_add(["1,234.56"]) == Decimal("1234.56")


def test_eu_format():
    assert run_add(["1.234,56"]) == Decimal("1234.56")


def test_currency():
    assert run_add(["$1,000.50", "€2.000,50"]) == Decimal("3001")


def test_binary():
    assert run_add(["0b1010"]) == Decimal(10)


def test_octal():
    assert run_add(["0o755"]) == Decimal(493)


def test_hex():
    assert run_add(["0xFF"]) == Decimal(255)


def test_malformed():
    with pytest.raises(Exception):
        run_add(["1.2.3"])
