class Reverse:
    def __init__(self, string):
        self.string = string
    def display(self):
        return (self.string[::-1])

b = Reverse("charvik")
print(b[::-1])