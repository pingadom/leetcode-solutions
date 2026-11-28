class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.ptr = 0
        self.max_len = 1

    def visit(self, url: str) -> None:
        self.ptr += 1

        if self.ptr < len(self.history):
            self.history[self.ptr] = url
        else:
            self.history.append(url)

        self.max_len = self.ptr + 1

    def back(self, steps: int) -> str:
        self.ptr = max(0, self.ptr - steps)
        return self.history[self.ptr]

    def forward(self, steps: int) -> str:
        self.ptr = min(self.ptr + steps, self.max_len - 1)
        return self.history[self.ptr]