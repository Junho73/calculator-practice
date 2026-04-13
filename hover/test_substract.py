import unittestfromcalculator
import add, subtract, multiply, divide

class TestCalculator(unittest.TestCase):
    def test_subtract_positive(self): self.assertEqual(subtract(10, 3), 7)
    def test_subtract_negative(self): self.assertEqual(subtract(-5, -3), -2)