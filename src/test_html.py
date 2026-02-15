import unittest

from html import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_none_prop_output (self):
        Hnode = HTMLNode(props=None)
        result = Hnode.props_to_html()
        self.assertEqual(result, "")
    def test_empty_prop_output (self):
        Hnode = HTMLNode(props={})
        result = Hnode.props_to_html()
        self.assertEqual(result, "")
    def test_html_node_prop_produces_expected_result(self):
        Hnode = HTMLNode(props={"href":"a",
                                "target":"b"})
        result = Hnode.props_to_html()
        self.assertTrue(result.startswith(" "))
        self.assertIn(' href="a"', result)
        self.assertIn(' target="b"', result)

        
class TestLeafNode(unittest.TestCase):    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    def test_leaf_with_None_tag_to_html(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")
    def test_leaf_with_None_value_to_html(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html() 