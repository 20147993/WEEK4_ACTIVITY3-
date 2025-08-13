# organisation.py


class Organisation:
    def __init__(self, name):
        self.name = name
        self.contacts = []
# TODO: Step1
# TODO attributes for org: name
# TODO behaviours for org: addContact()

    def add_contact(self, contact):
        self.contacts.append(contact)
# many contacts
