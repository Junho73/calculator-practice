importunittest
fromcalculatorimportadd, subtract, multiply, divide

classTestCalculator(unittest.TestCase):
    
# ── 덧셈 테스트 ──────────────────────────
    
deftest_add_positive(self):    self.assertEqual(add(3, 5), 8)
    
deftest_add_negative(self):    self.assertEqual(add(-3, -5), -8)
    
deftest_add_mixed(self):       self.assertEqual(add(10, -3), 7)
    
deftest_add_zero(self):        self.assertEqual(add(5, 0), 5)