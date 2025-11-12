from enum import Enum
import re
import functools

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING="heading"
    CODE="code"
    QUOTE="quote"
    UNORDERED_LIST="unordered_list"
    ORDERED_LIST="ordered_list"    

class BlockRegex(Enum):
    HEADING=r"^#{1,6}\s+"
    CODE=r"^```.*```$"
    QUOTE=r"^>\s+"
    UNORDERED_LIST=r"^-\s+"
    ORDERED_LIST=r"^\d+\.\s+"
    

    
def markdown_to_blocks(markdown):
    return list(filter(lambda x: x != "", map(lambda x: x.strip(), markdown.split('\n\n'))))

def block_to_block_type(block):
    if re.match(r"^#{1,6}\s+", block):
        return BlockType.HEADING
    elif re.match(r"```.*```$", block, flags=re.DOTALL):
        return BlockType.CODE
    else:
        split_lines = block.split('\n')
        if functools.reduce(lambda x, y: x and re.match(r"^>\s*", y.strip()), split_lines, True):
            return BlockType.QUOTE
        elif functools.reduce(lambda x, y: x and re.match(r"^-\s+", y.strip()), split_lines, True):
            return BlockType.UNORDERED_LIST
        elif functools.reduce(lambda x, y: x and re.match(r"^\d+\.\s+", y.strip()), split_lines, True):
            return BlockType.ORDERED_LIST
        else:
            return BlockType.PARAGRAPH
