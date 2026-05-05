class BrowserHistory:
    def __init__(self, homepage):
        self.current_page = homepage
        self.back_stack = []
        self.forward_stack = []

    def visit(self, page):
        self.back_stack.append(self.current_page)
        self.current_page = page
        self.forward_stack.clear()

    def back(self):
        if self.back_stack:
            self.forward_stack.append(self.current_page)
            self.current_page = self.back_stack.pop()
        return self.current_page

    def forward(self):
        if self.forward_stack:
            self.back_stack.append(self.current_page)
            self.current_page = self.forward_stack.pop()
        return self.current_page


def main():
    history = BrowserHistory("A")
    history.visit("B")
    history.visit("C")

    history.back()
    history.forward()
    history.back()

    print(f"Current Page: {history.current_page}")


if __name__ == "__main__":
    main()
