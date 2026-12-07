import sys

 
class Contact:
    """
        Description: Contact class to store a specific contact information
        
        :param name: Contact's name
        :type name: str
        :param number: Contact's number
        :type name: str
        :param email: Contact's email
        :type name: str
        :raise TypeError: If name, number or email is not an int
    """
    def __init__(self, name='', number='', email=''):
        self._name = name
        self._number = number
        self._email = email


class ContactBook:
    """
        Description: Class designed to store Contact class objects and perform operations against
    """
    def __init__(self):
        self._contacts = []


    def add(self, contact: Contact) -> bool:
        ...


    def search(self, name: str) -> Contact:
        ...


    def delete(self, name: str) -> bool:
        ...


    def save_to_file() -> bool:
        ...


def main():
    print("hello, world")


if __name__ == "__main__":
    main()