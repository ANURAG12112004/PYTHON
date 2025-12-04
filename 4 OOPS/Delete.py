class Sample:
    def __init__(self):
        self.name = "Sample"

s = Sample()
del s.name  # Deletes attribute
# print(s.name)  # AttributeError
