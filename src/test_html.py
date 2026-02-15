import unittest

from html import HTMLNode


class TestTextNode(unittest.TestCase):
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
    