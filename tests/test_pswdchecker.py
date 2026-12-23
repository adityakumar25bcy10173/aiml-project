import unittest

from pswdchecker import assess_password


class PasswordAssessmentTests(unittest.TestCase):
    def test_all_rules_pass(self):
        result = assess_password("VeryStrongPass123!")
        self.assertEqual(result.score, 5)
        self.assertEqual(result.strength, "STRONG")
        self.assertEqual(result.feedback, [])

    def test_empty_password_is_weak(self):
        result = assess_password("")
        self.assertEqual(result.score, 0)
        self.assertEqual(result.strength, "WEAK")
        self.assertEqual(len(result.feedback), 5)

    def test_missing_special_character_is_medium(self):
        result = assess_password("VeryStrongPass123")
        self.assertEqual(result.score, 4)
        self.assertEqual(result.strength, "MEDIUM")
        self.assertIn("Add a special character.", result.feedback)

    def test_non_string_input_is_rejected(self):
        with self.assertRaises(TypeError):
            assess_password(None)


if __name__ == "__main__":
    unittest.main()
