class RomanNumeralConverter:
    def __init__(self, number):
        self.number = number

    def convert(self):
        if not 1 <= self.number <= 3999:
            return "Number must be between 1 and 3999"

        roman_map = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

        num = self.number
        roman_numeral = ""

        for value, symbol in roman_map:
            while num >= value:
                roman_numeral += symbol
                num -= value

        return roman_numeral


# Example usage
converter = RomanNumeralConverter(1994)
print(converter.convert())  # Output: MCMXCIV
