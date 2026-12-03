

class Parent:
    def greetP(self):
        return "hello from parent"


class Child(Parent):

    def __init__(self, title):
        self.title = title


    def greetC(self):

        return "hello from child" + " " + self.title


a = Child("abc")
b = a.greetC()
print(b)

