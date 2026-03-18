from collections import UserDict
from typing import List, Optional


class Field:
    """Base class for all record fields."""

    def __init__(self, value: str) -> None:
        """Store the provided field value."""
        self.value = value

    def __str__(self) -> str:
        """Return the string representation of the field value."""
        return str(self.value)


class Name(Field):
    """Class for storing a contact name."""


class Phone(Field):
    """Class for storing a validated phone number."""

    def __init__(self, value: str) -> None:
        """Validate and store a phone number with exactly 10 digits."""
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits")
        super().__init__(value)


class Record:
    """Class for storing a contact name and related phone numbers."""

    def __init__(self, name: str) -> None:
        """Create a record with a required name and an empty phone list."""
        self.name = Name(name)
        self.phones: List[Phone] = []

    def add_phone(self, phone: str) -> None:
        """Add a validated phone number to the contact."""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        """Remove a phone number from the contact by its value."""
        phone_to_remove = self.find_phone(phone)
        if phone_to_remove is None:
            raise ValueError(f"Phone number '{phone}' not found")

        self.phones.remove(phone_to_remove)

    def edit_phone(self, old: str, new: str) -> None:
        """Replace an existing phone number with a new validated value."""
        phone_to_edit = self.find_phone(old)
        if phone_to_edit is None:
            raise ValueError(f"Phone number '{old}' not found")

        phone_to_edit.value = Phone(new).value

    def find_phone(self, phone: str) -> Optional[Phone]:
        """Find and return a phone object by its value."""
        for saved_phone in self.phones:
            if saved_phone.value == phone:
                return saved_phone
        return None

    def __str__(self) -> str:
        """Return a readable string with the contact name and phone list."""
        phones = "; ".join(phone.value for phone in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    """Dictionary-like class for storing contact records by name."""

    def add_record(self, record: Record) -> None:
        """Add a contact record to the address book."""
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        """Find and return a record by contact name."""
        return self.data.get(name)

    def delete(self, name: str) -> None:
        """Delete a record by contact name."""
        if name not in self.data:
            raise KeyError(f"Record with name '{name}' not found")

        del self.data[name]


if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    for name, record in book.data.items():
        print(record)

    john = book.find("John")
    if john is not None:
        john.edit_phone("1234567890", "1112223333")
        print(john)

        found_phone = john.find_phone("5555555555")
        print(f"{john.name}: {found_phone}")

    book.delete("Jane")

    for invalid_phone in ("123", "abcdefghij"):
        try:
            Phone(invalid_phone)
        except ValueError as error:
            print(error)
