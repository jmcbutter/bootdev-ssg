import unittest
from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("a", "This is an HTML node", [], { "href": "https://www.example.com" })
        self.assertEqual(repr(node), "HTMLNode(a, This is an HTML node, [], {'href': 'https://www.example.com'})")

    def test_props(self):
        node = HTMLNode("a", "This is an HTML node", [], { "href": "https://www.example.com", "_target": "blank" })
        self.assertEqual(node.props_to_html(), " href=\"https://www.example.com\" _target=\"blank\"")

    def test_to_html(self):
        node = HTMLNode("a", "This is an HTML node", [], { "href": "https://www.example.com", "_target": "blank" })
        self.assertRaises(NotImplementedError)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "<a href=\"https://www.google.com\">Click me!</a>")

    def test_leaf_no_value(self):
        node = LeafNode("a", None, {"href": "https://www.google.com"})
        self.assertRaises(ValueError)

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

    def test_to_html_with_multiple_grandchildren_and_children(self):
        grandchild_node = LeafNode("b", "grandchild")
        grandchild_node2 = LeafNode("b", "grandchild2")
        grandchild_node3 = LeafNode("b", "grandchild3")
        grandchild_node4 = LeafNode("b", "grandchild4")        
        child_node = ParentNode("span", [grandchild_node, grandchild_node2, grandchild_node3])
        child_node2 = ParentNode("span", [grandchild_node4])
        parent_node = ParentNode("div", [child_node, child_node2])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b><b>grandchild2</b><b>grandchild3</b></span><span><b>grandchild4</b></span></div>",
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_title_extraction(self):
        md = """
# This is the first heading

This text should not be included
"""

        self.assertEqual(
            extract_title(md),
            "This is the first heading"
        )

    def test_title_extraction_continued(self):
        md = """
# This is the first heading
This is the first heading continued

This text should not be included
"""

        self.assertEqual(
            extract_title(md),
            "This is the first heading This is the first heading continued"
        )

    def test_title_extraction_not_first(self):
        md = """
## This is not the first heading

# This is the first heading


This text should not be included
"""

        self.assertEqual(
            extract_title(md),
            "This is the first heading"
        )        
        
