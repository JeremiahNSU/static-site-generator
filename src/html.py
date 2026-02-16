class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children =children
        self.props = props
    def to_html(self):
        raise NotImplementedError
    def props_to_html(self):
        if not self.props:
            return ""
        result_string = ""
        for key in self.props:
             new_string = f' {key}="{self.props[key]}"'
             result_string += new_string
        return result_string
    
    def __repr__(self):
        f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, children=None, props=props)

    def to_html(self):
        if None == self.value:
            raise ValueError
        if not self.tag:
            return self.value
        return  f"<{self.tag}{super().props_to_html()}>{self.value}</{self.tag}>" 

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, value=None, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError
        if self.children is None:
            raise ValueError("ParentNode must have a list of children")
        return f"<{self.tag}{super().props_to_html()}>" + "".join([child.to_html() for child in self.children]) + f"</{self.tag}>"