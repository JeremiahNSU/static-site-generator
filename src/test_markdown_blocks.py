import unittest
from textnode import TextNode, TextType
from markdown_blocks import markdown_to_blocks

class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_markdown_to_blocks_empty(self):
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, []) 

    def test_markdown_to_blocks_no_double_newline(self):
        md = "This is a paragraph without double newlines"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a paragraph without double newlines"])
    def test_markdown_to_blocks_multiple_double_newlines(self):
        md = "This is a paragraph\n\n\n\nThis is another paragraph"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a paragraph", "This is another paragraph"])
    
    def test_markdown_to_blocks_leading_newlines(self):
        md = "\n\nThis is a paragraph with leading newlines"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a paragraph with leading newlines"]) 

    def test_markdown_to_blocks_trailing_newlines(self):
        md = "This is a paragraph with trailing newlines\n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a paragraph with trailing newlines"])
    
    def test_markdown_to_blocks_newlines_in_middle(self):
        md = "Paragraph 1\n\n  \n\nParagraph 2"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Paragraph 1", "Paragraph 2"])

    def test_markdown_to_blocks_line_with_leading_and_trailing_whitespace(self):
        md = "   This is a paragraph with leading and trailing whitespace   "
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a paragraph with leading and trailing whitespace"])
if __name__ == "__main__":
    unittest.main()