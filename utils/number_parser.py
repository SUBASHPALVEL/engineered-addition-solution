import re
from decimal import Decimal
from exceptions.invalid_number_error import InvalidNumberError


class NumberParser:
    """Parses numbers from text in many formats."""

    _currency_symbols = r"[$€£¥₹]"

    _binary_re = re.compile(r"^0b[01]+$", re.IGNORECASE)
    _octal_re = re.compile(r"^0o[0-7]+$", re.IGNORECASE)
    _hex_re = re.compile(r"^0x[0-9a-f]+$", re.IGNORECASE)

    def parse(self, text: str) -> Decimal:
        """Parse a single number string in multiple formats."""

        raw = text.strip()

        # Currency
        raw = re.sub(self._currency_symbols, "", raw)

        # Binary
        if self._binary_re.match(raw):
            return Decimal(int(raw, 2))

        # Octal
        if self._octal_re.match(raw):
            return Decimal(int(raw, 8))

        # Hexadecimal
        if self._hex_re.match(raw):
            return Decimal(int(raw, 16))

        # European format
        if re.match(r"^\d{1,3}(\.\d{3})*,\d{1,}$", raw):
            cleaned = raw.replace(".", "").replace(",", ".")
            return Decimal(cleaned)

        # US format with commas
        if re.match(r"^\d{1,3}(,\d{3})*(\.\d+)?$", raw):
            cleaned = raw.replace(",", "")
            return Decimal(cleaned)

        # Scientific notation and normal decimal
        try:
            return Decimal(raw)
        except Exception:
            raise InvalidNumberError(f"Invalid numeric format: {text}")

    def parse_list(self, items):
        for item in items:
            yield self.parse(item)


NUMBER_PARSER = NumberParser()
