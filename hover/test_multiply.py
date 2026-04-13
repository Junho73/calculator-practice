
def test_multiply_positive(self): self.assertEqual(multiply(4, 5), 20)
    
def test_multiply_negative(self): self.assertEqual(multiply(-4, 5), -20)
    
def test_multiply_zero(self):    self.assertEqual(multiply(100, 0), 0)