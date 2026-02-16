import unittest

from html import HTMLNode, LeafNode, ParentNode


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


class TestParentNode(unittest.TestCase):  
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", [])
        self.assertEqual(parent_node.to_html(), "<div></div>")     

    def test_to_html_parent_with_None_tag(self):
        parent_node = ParentNode(None, [])
        with self.assertRaises(ValueError):
            parent_node.to_html() 


    def test_to_html_with_leaf_child_and_parent_child(self):
        grandchild_node = LeafNode("b", "grandchild")
        parent_child = ParentNode("span", [grandchild_node])
        leaf_child = LeafNode("crack", "value")
        parent_node = ParentNode("div", [parent_child, leaf_child])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span><crack>value</crack></div>",
        )



if __name__ == "__main__":
    unittest.main()