# Person is a CLASS.
# A class defines a type (a blueprint for creating Person objects).
class Person:
   # In __init__, self refers to the newly created Person object being initialized.
    def __init__(self, name: str):
       # self refers to the specific Person object that this method is working with.

        # We store the value of "name" inside that object.
        self.name = name


# This is a separate function, NOT a method of the Person class.
#
# one_person is a PARAMETER.
# ": Person" is a type annotation saying that one_person
# is expected to contain an object (instance) of the Person class.
def get_person_name(one_person: Person):
    # one_person refers to the Person object passed into this function.
    # ".name" accesses the "name" attribute stored inside that object.
    return one_person.name


# Person is the CLASS.
# Person("Roxie") creates an OBJECT (instance) of that class.
# The variable "person" now refers to that object.
person = Person("Roxie")


# Pass the OBJECT "person" to the separate function.
# The function receives that same object through the parameter "one_person".
name = get_person_name(person)


# The function returned the name stored inside the Person object.
print(name)

"""
# Mental model
Person
  ↓
CLASS

Person("Roxie")
  ↓
OBJECT / INSTANCE
  ↓
person
  ↓
passed to function
  ↓
one_person
# And because that object came from the Person class:

one_person → Person instance

The three terms to remember:

Person       → class/type
person       → variable referring to a Person object
one_person   → parameter referring to the variable that holds person.
"""
