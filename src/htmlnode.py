from block_markdown import *
from inline_markdown import *

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        html_string = ""

        if self.props is not None:
            for key in self.props:
                html_string += f" {key}=\"{self.props[key]}\""

        return html_string

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("Value is None")

        if self.tag is None:
            return f"{self.value}"

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
        

        
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("No tag")

        if self.children is None:
            raise ValueError("No children")

        html_string = f"<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            html_string += child.to_html()
        html_string += f"</{self.tag}>"
        return html_string
            
def text_to_children(text):
    text_nodes = text_to_text_nodes(text)
    child_nodes = []
    for node in text_nodes:
        node_text = " ".join(list(map(lambda x: x, node.text.split("\n"))))
        match node.text_type:
            case TextType.BOLD:
                child_nodes.append(LeafNode("b", node_text))    
            case TextType.ITALIC:
                child_nodes.append(LeafNode("i", node_text))
            case TextType.CODE:
                child_nodes.append(LeafNode("code", node_text))
            case TextType.LINK:
                child_nodes.append(LeafNode("a", node_text, {"href": node.url}))
            case TextType.IMAGE:
                child_nodes.append(ParentNode("img", [], {"src": node.url, "alt": node_text}))
            case _:
                child_nodes.append(LeafNode(None, node_text))
    return child_nodes

def block_to_parent(block_text):
    block_type = block_to_block_type(block_text)
    match block_type:
        case BlockType.PARAGRAPH:
            return ParentNode("p", text_to_children(block_text))
        case BlockType.HEADING:
            level = block_text.split(' ')[0].count('#')
            return ParentNode(f"h{level}", text_to_children(block_text.lstrip("#").lstrip()))
        case BlockType.CODE:
            return ParentNode(f"pre", [LeafNode("code", block_text.removeprefix("```").removesuffix("```").lstrip())])
        case BlockType.QUOTE:
            quote_lines = " ".join(list(map(lambda x: x.removeprefix(">").lstrip(), block_text.split('\n'))))
            return LeafNode("blockquote", quote_lines)
        case BlockType.UNORDERED_LIST:
            list_items = list(map(lambda x: ParentNode("li", text_to_children(x.lstrip("-").lstrip())), block_text.split('\n')))
            return ParentNode("ul", list_items)
        case BlockType.ORDERED_LIST:
            list_items = list(map(lambda x: ParentNode("li", text_to_children(x.lstrip("1234567890.").lstrip())), block_text.split('\n')))
            return ParentNode("ol", list_items)
    
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    child_nodes = []
    for block in blocks:
        child_nodes.append(block_to_parent(block))
    return ParentNode("div", child_nodes)

def extract_title(markdown):
    title_match = re.search("(?:^|\n)#\s((.+)\n)*", markdown)
    if title_match:
        return title_match.group(0).lstrip("#\n").strip().replace("\n", " ")
