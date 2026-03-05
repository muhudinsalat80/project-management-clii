class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": self.tasks
        }