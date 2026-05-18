import unittest
from grade_system import GradeSystem


class TestGradeSystem(unittest.TestCase):

    def setUp(self):
        self.gs = GradeSystem()

    def test_A_plus(self):
        self.assertEqual(self.gs.calculate_grade(95), "A+")

    def test_A(self):
        self.assertEqual(self.gs.calculate_grade(85), "A")

    def test_B(self):
        self.assertEqual(self.gs.calculate_grade(75), "B")

    def test_C(self):
        self.assertEqual(self.gs.calculate_grade(65), "C")

    def test_D(self):
        self.assertEqual(self.gs.calculate_grade(55), "D")

    def test_F(self):
        self.assertEqual(self.gs.calculate_grade(40), "F")

    def test_negative_marks(self):
        with self.assertRaises(ValueError):
            self.gs.calculate_grade(-5)

    def test_marks_above_100(self):
        with self.assertRaises(ValueError):
            self.gs.calculate_grade(105)

    def test_string_input(self):
        with self.assertRaises(TypeError):
            self.gs.calculate_grade("abc")


if __name__ == "__main__":
    unittest.main()