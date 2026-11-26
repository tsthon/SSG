import unittest
from textnode import TextNode, TextType
from extract import text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_neq(self):
        node = TextNode("This is a text node", TextType.LINK)
        node2 = TextNode("This is also a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
    
    def test_url(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.bootdev.com")
        node2 = TextNode("This is a text node", TextType.LINK, "https://www.bootdev.com")
        self.assertEqual(node, node2)

    def test_nurl(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.bootdev.com")
        node2 = TextNode("This is a text node", TextType.LINK,)
        self.assertNotEqual(node, node2)

class TestTextToTextNodes(unittest.TestCase):
    def test_text_to_textnodes_1(self):
        nodes = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        self.assertEqual(nodes, 
        [
    TextNode("This is ", TextType.TEXT),
    TextNode("text", TextType.BOLD),
    TextNode(" with an ", TextType.TEXT),
    TextNode("italic", TextType.ITALIC),
    TextNode(" word and a ", TextType.TEXT),
    TextNode("code block", TextType.CODE),
    TextNode(" and an ", TextType.TEXT),
    TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
    TextNode(" and a ", TextType.TEXT),
    TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
    )

    def test_text_to_textnodes_2(self):
        nodes = text_to_textnodes("")
        self.assertEqual(nodes, 
        []
    )


if __name__ == "__main__":
    unittest.main()