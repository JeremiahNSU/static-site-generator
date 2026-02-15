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
    #  if result_string != "":
            #      result_string += "/n"
    def __repr__(self):
        print(self)
    