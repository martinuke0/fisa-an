import unittest
from fisa_an.core import run

class Tests(unittest.TestCase):
    def test_sums(self):
        months = [{"id": "a", "share": 0.25}, {"id": "b", "share": 0.75}]
        result = run({"kwp": 2, "specific_yield": 1000}, {"months": months})
        self.assertEqual(result["annual_kwh"], 2000)
        self.assertEqual(sum(m["kwh"] for m in result["months"]), 2000)

if __name__ == '__main__':
    unittest.main()
