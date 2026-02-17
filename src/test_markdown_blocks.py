import unittest
from textnode import TextNode, TextType
from markdown_blocks import markdown_to_blocks, block_to_block_type, BlockType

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

    def block_to_block_type_heading(self):
        block = "# This is 1 heading"
        block2 = "## This is 2 heading"
        block3 = "### This is 3 heading"
        block4 = "#### This is 4 heading"
        block5 = "##### This is 5 heading"
        block6 = "###### This is 6 heading"
        block_type = block_to_block_type(block)
        block_type2 = block_to_block_type(block2)
        block_type3 = block_to_block_type(block3)
        block_type4 = block_to_block_type(block4)
        block_type5 = block_to_block_type(block5)
        block_type6 = block_to_block_type(block6)
        self.assertEqual(block_type, BlockType.HEADING)
        self.assertEqual(block_type2, BlockType.HEADING)
        self.assertEqual(block_type3, BlockType.HEADING)
        self.assertEqual(block_type4, BlockType.HEADING)
        self.assertEqual(block_type5, BlockType.HEADING)
        self.assertEqual(block_type6, BlockType.HEADING)
    def block_to_block_type_unordered_list(self):
        block = "- Item one\n- Item two"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)
    def block_to_block_type_ordered_list(self):
        block = "1. First item\n2. Second item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)
    def block_to_block_type_quote(self):
        block = "> This is a quote"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.QUOTE)
    def block_to_block_type_code(self):
        block = "```\nThis is a code block\n```"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.CODE)
    def block_to_block_type_paragraph(self):
        block = "This is a paragraph"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    
    def block_to_block_type_ordered_list_out_of_order(self):
        block = "1. First item\n3. Third item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_ordered_list_not_starting_with_1(self):
        block = "2. First item\n3. Second item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_header_without_space(self):
        block = "#This is not a heading"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_unordered_list_without_space(self):
        block = "-This is not a list item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_paragraph_with_no_leading_space(self):
        block = "This is a paragraph\nwith a newline"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_code_block_without_newlines(self):
        block = "```This is not a code block```"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def block_to_block_type_ordered_list_without_space_after_number(self):
        block = "1.First item\n2.Second item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    

if __name__ == "__main__":
    unittest.main()