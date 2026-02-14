import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_url_is_none(self):
        # Create a node where we expect the URL to be None
        node = TextNode("This is a text node", TextType.BOLD)
        # Assert that the node's url is indeed None
        self.assertIsNone(node.url)

    def test_url_is_not_none(self):
        # Create a node with a specific URL
        node = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev")
        # Assert that the node's url matches what we provided
        self.assertEqual(node.url, "https://www.boot.dev")

    def test_text_type_is_different(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node.text_type, TextType.BOLD)

    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev")
        node2 = TextNode("What's a text node?", TextType.PLAIN)
        self.assertNotEqual(node, node2)
        
if __name__ == "__main__":
    unittest.main()
