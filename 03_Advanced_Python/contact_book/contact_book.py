import logging
logging.basicConfig(
    level = logging.INFO,
    format = "%(levelname)s - %(message)s"
)

class ContactBook:

    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone):
        if not name or not phone :
            logging.error("Name and phone no. cannot be empty")
            raise ValueError("Name and phone no. cannot be empty")

        if name in self.contacts:
            logging.warning("contact alraedy exists")
            raise ValueError("contact alraedy exists")

        self.contacts[name] = phone
        logging.info("contact added successfully")

    def view_contacts(self):
        if not self.contacts:
            logging.warning("Contact book is empty")
            return {}

        logging.info("Displaying all contacts")
        return self.contacts.copy()

    def search_contact(self,name):
        if name in self.contacts:
            logging.info("contact found")
            return self.contacts[name]

        logging.warning("contact not found")
        return None

    def delete_contact(self,name):
        if name not in self.contacts:
            logging.error("Contact does not exist")
            raise KeyError("Contact does not exist")
        del self.contacts[name]
        logging.info("contact deleted successfully")
        return True
    