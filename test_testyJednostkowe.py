import unittest
from testyJednostkowe import dodawanie, odejmowanie

class TestKalkulator(unittest.TestCase):
    #Każda metoda testująca powinna zaczynać sie od test_
    def test_dodawanie(self):
        self.assertEqual(dodawanie(2,3), 5)
    def test_odejmowanie(self):
        self.assertGreater(odejmowanie(5,3),1)

if __name__ =="__main__":
    unittest.main()
