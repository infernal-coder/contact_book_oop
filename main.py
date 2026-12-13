import csv
from email_validator import validate_email, EmailNotValidError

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
    """Class designed to store Contact class objects and perform operations against"""
    HEADERS = ["name", "number", "email"]
    FILENAME = "contacts.csv"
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
        if contact is None:
            return False
        self._contacts.remove(contact)
        return True

    def save_to_file(self) -> bool:
        """Save ContactBook to CSV file"""
        try:
            with open(self.FILENAME, "w", newline='', encoding="utf-8") as csvfile:
                dict_writer = csv.DictWriter(csvfile, fieldnames=self.HEADERS)
                dict_writer.writeheader()
                for contact in self._contacts:
                    dict_writer.writerow({"name": contact.name, "number": contact.number, "email": contact.email})
                return True
        except OSError:
            print("ERROR::Unable to open file")
            return False

    def load_from_file(self) -> bool:
        try:
            with open(self.FILENAME, encoding="utf-8", newline="") as csvfile:
                dict_reader = csv.DictReader(csvfile)
                for contact in dict_reader:
                    self._contacts.append(Contact(contact["name"], contact["number"], contact["email"]))
                return True
        except FileNotFoundError:
            return False


    def print_list(self):
        for contact in self._contacts:
            print(contact)


def main():
    MENU = """1) ADD\n2) SEARCH\n3) DELETE\n4) LIST\n5) SAVE\n6) QUIT\n> """
    book = ContactBook()

    book.load_from_file()

    while True:
        try:
            choice: int = int(input(MENU))
            match choice:
                case 1:
                    name: str = input("Name: ")
                    number: str = input("Number: ")
                    email: str = input("Email: ")
                    try:
                        emailinfo = validate_email(email, check_deliverability=False)
                        email = emailinfo.normalized
                    except EmailNotValidError as e:
                        print(f"ERROR::Unable to add email address: {str(e)}")
                        continue
                    book.add(Contact(name,number,email))
                case 2:
                    name = input("Name to search: ")
                    contact = book.search(name)
                    if contact is None:
                        print("Name not found.")
                    else:
                        print(contact)
                case 3:
                    name = input("Name to delete: ")
                    if book.delete(name):
                        print("Contact deleted.")
                    else:
                        print("Contact does not exist.")
                case 4:
                    book.print_list()
                case 5:
                    if book.save_to_file():
                        print("File saved.")
                    else:
                        print("Unable to save file.")
                case 6:
                    save = input("Save before exiting? (y/n): ").strip().lower()
                    if save == "y" or "yes":
                        if book.save_to_file():
                            print("File saved.")
                        else:
                            print("Unable to save file.")
                    break
                case _:
                    print("Invalid input, select 1 - 6")
        except ValueError:
            print("Invalid input, select 1 - 6")


if __name__ == "__main__":
    main()