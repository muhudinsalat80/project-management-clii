class User:
    def __init__(self, name):
        self.name = name
        self.projects = []

    def to_dict(self):
        return {
            "name": self.name,
            "projects": self.projects
        }