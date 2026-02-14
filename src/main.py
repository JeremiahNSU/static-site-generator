from textnode import *
def main():
    textN_object  = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(textN_object.__repr__())


if __name__ == "__main__":
    main()