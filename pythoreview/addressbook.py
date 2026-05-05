class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return self.name + " " + str(self.phone) + " " + self.email


class AddressBook:
    def __init__(self):
        self.contacts = {}

    # Create
    def add_contact(self, name, phone, email):
        if name in self.contacts:
            print("already added")
        else:
            self.contacts[name] = Contact(name, phone, email)
            print("added")

    # Read
    def view_contact(self):
        if not self.contacts:
            print("not found")
        else:
            for contact in self.contacts.values():
                print(contact)

    # Update
    def update_contact(self, name, phone=None, email=None):
        if name in self.contacts:
            if phone:
                self.contacts[name].phone = phone
            if email:
                self.contacts[name].email = email
            print("updated")
        else:
            print("not found.")

    # Delete
    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print("deleted")
        else:
            print("not found")


def main():
    book = AddressBook()

    book.add_contact("pushpak", 8979123454, "ps@gmail.com")
    book.add_contact("abhay", 1234567890, "abhay@gmail.com")

    book.view_contact()

    book.update_contact("pushpak", 7078128388, "pushpak@gmail.com")

    book.view_contact()

    book.delete_contact("abhay")

    book.view_contact()


if __name__ == "__main__":
    main()