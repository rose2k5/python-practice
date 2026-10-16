class Person:
    def __init__(self, name:str):
        self.name = name

def get_Person_name(one_Person:Person):
        return one_Person
person = Person("Rose")
name = get_Person_name(person)