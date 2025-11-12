import unittest
from textnode import TextType, TextNode
from block_markdown import *

class TestBlockMarkdown(unittest.TestCase):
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

    def test_heading_block(self):
        block_md = "# This is a heading"
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.HEADING
        )    

    def test_malformed_heading_block(self):
        block_md = "####### This is a heading"
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )    

    def test_code_block(self):
        block_md = """```
        function testFunction() {
          const x = "test"
          return x
        }
        ```"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.CODE
        )

    def test_malformed_code_block(self):
        block_md = """```
        function testFunction() {
          const x = "test"
          return x
        }
        `"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )

    def test_quote_block(self):
        block_md = """> Quoted text
> More quoted text
> The most quoted text"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.QUOTE
        )            

    def test_malformed_quote_block(self):
        block_md = """> Quoted text
abc > Unquoted text
> The most quoted text"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )            


    def test_unordered_list_block(self):
        block_md = """- List Text
        - This is unordered
- This is really unordered"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.UNORDERED_LIST
        )            

    def test_malformed_unordered_list_block(self):
        block_md = """- List Text
        abc - This is unordered
- This is really unordered"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )            

    def test_ordered_list_block(self):
        block_md = """1. List Text
        2. This is unordered
3. This is really unordered"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.ORDERED_LIST
        )            

    def test_malformed_ordered_list_block(self):
        block_md = """1. List Text
abc        2. This is unordered
3. This is really unordered"""
        block_type = block_to_block_type(block_md)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )                    
