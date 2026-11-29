import unittest
from main import count_lines, count_words, analyze_text


class TestTextAnalyzer(unittest.TestCase):

    def test_count_lines_empty(self):
        self.assertEqual(count_lines(""), 0)

    def test_count_lines_multiple(self):
        text = "नमस्ते दुनिया\nयह हिंदी टेक्स्ट है\nलाइन तीन"
        self.assertEqual(count_lines(text), 3)

    def test_count_words_empty(self):
        self.assertEqual(count_words(""), 0)

    def test_count_words_hindi(self):
        text = "नमस्ते दुनिया यह हिंदी टेक्स्ट है"
        self.assertEqual(count_words(text), 6)

    def test_analyze_text(self):
        text = "पहला लाइन\nदूसरा लाइन"
        result = analyze_text(text)
        self.assertEqual(result["lines"], 2)
        self.assertEqual(result["words"], 4)


if __name__ == "__main__":
    unittest.main()
