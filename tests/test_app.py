import unittest
from app_mod import evaluate_needle_recall
class T(unittest.TestCase):
    def test_needle(self):
        res = evaluate_needle_recall({'10%': 'Code is 7491', '90%': 'Not found'}, '7491')
        self.assertEqual(res['recall'], 0.5)
if __name__ == '__main__': unittest.main()
