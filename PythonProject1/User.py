from operator import truediv


class User:

    def __init__(self, gender, weight, height, name, role):
        self.gender = gender
        self.weight = weight
        self.name = name
        self.height = height
        self.role = role

    def show(self):
        print("gender:", self.gender, "weight:",self.weight, "name:", self.name, "height:", self.height, "role:", self.role)

    def login (self, user, name, pass):
        if Username == "ada" and "pass" == "123":
            return True
        else:
            return False
