import re
from textnode import TextType, TextNode

def extract_markdown_images(text):
    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    
def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        split_node_text = node.text.split(delimiter)
        first_item_is_delimited = node.text.startswith(delimiter)
        for i in range(len(split_node_text)):
            item_is_delimited = (i % 2 == 1) or (i % 2 == 0 and first_item_is_delimited)
            if item_is_delimited and split_node_text[i] != "":
                new_nodes.append(TextNode(split_node_text[i], text_type))
            elif split_node_text[i] != "":
                new_nodes.append(TextNode(split_node_text[i], TextType.PLAIN))                


    return new_nodes

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        matches = extract_markdown_images(node.text)
        text = node.text
        if len(matches) > 0:
            for match in matches:
                image_alt = match[0]
                image_link = match[1]
                match_str = f"![{image_alt}]({image_link})"
                sections = text.split(match_str, 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.PLAIN))
                new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
                if len(sections) > 0:
                    text = sections[1]
        if text != "":
            new_nodes.append(TextNode(text, TextType.PLAIN))
                    
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        matches = extract_markdown_links(node.text)
        text = node.text        
        if len(matches) > 0:
            for match in matches:
                link_text = match[0]
                link_url = match[1]
                match_str = f"[{link_text}]({link_url})"
                sections = text.split(match_str, 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.PLAIN))
                new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
                if len(sections) > 0:
                    text = sections[1]

        if text != "":
            new_nodes.append(TextNode(text, TextType.PLAIN))
                    
    return new_nodes


def text_to_text_nodes(text):
    node = TextNode(text, TextType.PLAIN)
    nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    
    return nodes


