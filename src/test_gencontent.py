from gencontent import extract_title
import unittest

class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = """# Sample Title"""
        assert extract_title(markdown) == "Sample Title"

    def test_extract_title_with_extra_spaces(self):
        markdown = """#    Sample Title   """
        assert extract_title(markdown) == "Sample Title"

    def test_extract_title_with_multiple_lines(self):
        markdown = """# Sample Title
        This is some additional content."""
        assert extract_title(markdown) == "Sample Title"

    def test_extract_title_no_title(self):
        markdown = """This is some content without a title."""
        try:
            extract_title(markdown)
            assert False, "Expected an exception for missing title."
        except Exception as e:
            assert str(e) == "No title found in the markdown content."

if __name__ == "__main__":
    unittest.main()