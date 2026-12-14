# @Test(
# case(Argumet(引数), ),
# case(),
# case(),
# )
# def hoge():...

class Argument:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs


class Expected:
    def __init__(self, *expected):
        self.expected = expected


class Case:
    def __init__(self, argument: Argument, expected: Expected):
        self.argument = argument
        self.expected = expected
