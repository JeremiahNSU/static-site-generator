import unittest

from textnode import TextNode, TextType
from html import LeafNode, ParentNode, HTMLNode, text_node_to_html_node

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

    def test_text_to_html_plain_text(self):
        node = TextNode("This is a plain text node", TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a plain text node")     

    def test_text_to_html_bold_text(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node") 
    
    def test_text_to_html_italic_text(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic text node")     

    def test_text_to_html_code_text(self):
        node = TextNode("This is a code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code text node") 
    
    def test_text_to_html_link(self):
        node = TextNode("This is a link", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link")     
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})
    
    def test_text_to_html_image(self):
        node = TextNode("This is an image", TextType.IMAGE, "https://www.boot.dev/image.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "") 
        self.assertEqual(html_node.props, {"src": "https://www.boot.dev/image.png", "alt": "This is an image"})
    
    def test_text_to_html_invalid_type(self):
        node = TextNode("This is an invalid text node", "invalid_type")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

    
if __name__ == "__main__":
    unittest.main()
