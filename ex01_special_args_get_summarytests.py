import unittest
from ex01_special_args import get_summary
class GetSummaryTests(unittest.TestCase):
    
    def test_get_summary_for_valid_inputs(self):
        summary = get_summary(10, 20, 'vinod', False, 30)
        self.assertTrue(isinstance(summary, dict))
        self.assertEqual(summary['count'], 3)
        self.assertEqual(summary['sum'], 60)
        self.assertEqual(summary['average'], 20)


if __name__ == '__main__':
    unittest.main()
