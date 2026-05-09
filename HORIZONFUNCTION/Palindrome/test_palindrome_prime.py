import unittest
from palindrome_prime import is_palindromic_prime

class TestPalindromicPrime(unittest.TestCase):
    def test_valid_palindromic_primes(self):
        self.assertTrue(is_palindromic_prime(2))
        self.assertTrue(is_palindromic_prime(11))
        self.assertTrue(is_palindromic_prime(131))

    def test_non_palindrome_primes(self):
        self.assertFalse(is_palindromic_prime(13))
        self.assertFalse(is_palindromic_prime(19))

    def test_palindrome_non_primes(self):
        self.assertFalse(is_palindromic_prime(9))    
        self.assertFalse(is_palindromic_prime(121)) 

    def test_edge_cases(self):
        self.assertFalse(is_palindromic_prime(-131)) 
        self.assertFalse(is_palindromic_prime(0))
        self.assertFalse(is_palindromic_prime(1))

if __name__ == "__main__":
    unittest.main()
