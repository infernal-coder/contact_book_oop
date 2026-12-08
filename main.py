import csv


class Contact:
    """Contact class to store a specific contact information"""
    def __init__(self, name: str = '', number: str = '', email: str = ''):
        self._name = name
        self._number = number
        self._email = email

    def __str__(self):
        return f"Name: {self._name}, Mobile: {self._number}, Email: {self._email}"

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
    """Description: Class designed to store Contact class objects and perform operations against"""
    HEADERS = ["name", "number", "email"]
    def __init__(self):
        self._contacts = []

    @property
    def contacts(self):
        return self._contacts

    
    def add(self, contact: Contact) -> None:
        """Add a contact to the Contact Book"""
        self._contacts.append(contact)


    def search(self, name: str) -> Contact | None:
        """Search through list for a specific 'name'"""
        for contact in self._contacts:
            if contact.name.lower() == name.lower():
                return contact
        return None


    def delete(self, name: str) -> bool:
        """Delete a Contact from the ContactBook class"""
        contact = self.search(name)
        if contact == None:
            return False
        self._contacts.remove(contact)
        return True


    def save_to_file(self) -> bool:
        """Save ContactBook to CSV file"""
        try:
            with open("contacts.csv", "w", newline='', encoding="utf-8") as csvfile:
                dict_writer = csv.DictWriter(csvfile, fieldnames=self.HEADERS)
                dict_writer.writeheader()
                for contact in self._contacts:
                    dict_writer.writerow({"name": contact.name, "number": contact.number, "email": contact.email})
                return True
        except OSError:
            print("ERROR::Unable to open file")
            return False
        except Exception:
            print("ERROR::Unable to save ContactBook to file")
            return False


    def print_list(self):
        for contact in self._contacts:
            print(contact)


def main():
    contact_book = ContactBook()

    contact1 = Contact("A", "1", "a@a.com")
    contact2 = Contact("B", "2", "b@b.com")
    contact3 = Contact("C", "3", "c@c.com")

    contact_book.add(contact1)
    contact_book.add(contact2)
    contact_book.add(contact3)

    contact_book.print_list()

    contact_book.delete("C")

    contact_book.print_list()
    
    contact_book.save_to_file()


if __name__ == "__main__":
    main()