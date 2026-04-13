import unittestfromcalculator
import add, subtract, multiply, divide

class TestCalculator(unittest.TestCase):
    # ── 덧셈 테스트 ──────────────────────────
    
    def test_add_positive(self):    self.assertEqual(add(3, 5), 8)
    def test_add_negative(self):    self.assertEqual(add(-3, -5), -8)
    def test_add_mixed(self):       self.assertEqual(add(10, -3), 7)
    def test_add_zero(self):        self.assertEqual(add(5, 0), 5)
    # -- 뺄셈 테스트 ------
    def test_subtract_positive(self): self.assertEqual(subtract(10, 3), 7)
    def test_subtract_negative(self): self.assertEqual(subtract(-5, -3), -2)
    #-- 곱셈 테스트 --------
    def test_multiply_positive(self): self.assertEqual(multiply(4, 5), 20)
    def test_multiply_negative(self): self.assertEqual(multiply(-4, 5), -20)
    def test_multiply_zero(self):    self.assertEqual(multiply(100, 0), 0)