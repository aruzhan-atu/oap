import unittest
from module import temperature_state


class TestTemperatureState(unittest.TestCase):
    # 1. Қалыпты жағдайлар
    def test_normal_cold(self):
        self.assertEqual(temperature_state(-10), "суық")

    def test_normal_moderate(self):
        self.assertEqual(temperature_state(15), "қалыпты")

    def test_normal_hot(self):
        self.assertEqual(temperature_state(30), "ыстық")

    # 2. Шекаралық жағдайлар
    def test_boundary_zero_transition(self):
        self.assertEqual(temperature_state(-1), "суық")
        self.assertEqual(temperature_state(0), "қалыпты")

    def test_boundary_25_transition(self):
        self.assertEqual(temperature_state(25), "қалыпты")
        self.assertEqual(temperature_state(26), "ыстық")

    # 3. Қате / ерекше жағдайлар
    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            temperature_state("жылы")

    def test_invalid_none(self):
        with self.assertRaises(TypeError):
            temperature_state(None)


if __name__ == "__main__":
    unittest.main()
