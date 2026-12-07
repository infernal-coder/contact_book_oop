import csv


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

    def __str__(self):
        return f"Name: {self._name.title()}, Mobile: {self._number}, Email: {self._email}"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name: str):
        self._name = name

    @property
    def number(self):
        return self._number

    @number.setter
    def number(self, number: str):
        self._number = number

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, email: str):
        self._email = email


class ContactBook:
    """
        Description: Class designed to store Contact class objects and perform operations against
    """
    HEADERS = ["name", "number", "email"]
    def __init__(self):
        self._contacts = []

    @property
    def contacts(self):
        return self._contacts

    
    def add(self, contact: Contact) -> None:
        """
            Description: Add a contact to the Contact Book
            
            :param contact: Contact to be entered
            :type contact: A Contact class object Contact(name='', number='', email='')
            :return: None
        """
        self._contacts.append(Contact(contact.name.lower(), contact.number, contact.email))


    def search(self, name: str) -> Contact:
        """
        Description: Search through ContactBook list for a specific 'name'
        
        :param name: Contact's name to search for
        :type name: str
        :raise TypeError: If name is not an str
        :return: A Contact class object Contact(name='', number='', email='')
        :rtype: Contact
        """
        for contact in self._contacts:
            if contact.name.lower() == name.lower():
                return contact


    def delete(self, name: str) -> bool:
        """
            Delete a Contact from the ContactBook class
            
            :param name: Contact's name to delete
            :type name: sre
            :raise ValueError: If name isn't found
            :return: True or False depending if contact was found and deleted
            :rtype: bool
        """
        try:
            self._contacts.remove(self.search(name.lower()))
            return True
        except ValueError:
            print("ERROR::User not found in Contacts")
            return False


    def save_to_file(self) -> bool:
        """
        Description: Save ContactBook to CSV file
        
        :return: True or False if ContactBook can be saved to a file
        :rtype: bool
        """
 
        with open("contacts.csv", "w") as csvfile:
            try:
                dict_writer = csv.DictWriter(csvfile, fieldnames=ContactBook.HEADERS)
                dict_writer.writeheader()
                for contact in self._contacts:
                    dict_writer.writerow({"name": contact.name, "number": contact.number, "email": contact.email})
                return True
            except Exception:
                print("ERROR::Unable to save ContactBook to file")
                return False

def main():
    print("hello, world")
    contact1 = Contact("Akeem", "919-515-5741", "akeemf90@gmail.com")
    contact2 = Contact("Fuji", "919-515-5742", "fuji-90@gmail.com")
    contact_book = ContactBook()
    contact_book.add(contact1)
    contact_book.add(contact2)
    for contact in contact_book._contacts:
        print(contact)
    print(contact_book.search("Akeem"))
    contact_book.delete("Akeem")
    print("FINAL PRINT")
    for contact in contact_book._contacts:
        print(contact)
    contact_book.save_to_file()


if __name__ == "__main__":
    main()