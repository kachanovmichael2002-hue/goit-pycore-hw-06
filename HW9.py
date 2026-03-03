from collections import UserDict
from typing import List, Optional


class Field:
    def __init__(self, value: str) -> None:
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value: str) -> None:
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Телефон повинен містити 10 цифр")
        super().__init__(value)


class Record:
    def __init__(self, name: str) -> None:
        self.name: Name = Name(name)
        self.phones: List[Phone] = []

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        for i, phone in enumerate(self.phones):
            if phone.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError("Телефон не знайдено")

    def find_phone(self, phone: str) -> Optional[Phone]:
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self) -> str:
        phones_str = "; ".join(p.value for p in self.phones)
        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones_str}"
        )


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        return self.data.get(name)

    def delete(self, name: str) -> None:
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError("Контакт не знайдено")


def main() -> None:
    book = AddressBook()

    john = Record("John")
    john.add_phone("1234567890")
    john.add_phone("5555555555")
    book.add_record(john)

    jane = Record("Jane")
    jane.add_phone("9876543210")
    book.add_record(jane)

    print("ВСІ КОНТАКТИ:")
    for record in book.data.values():
        print(record)

    john_record = book.find("John")
    if john_record:
        john_record.edit_phone("1234567890", "1112223333")
        print("\nПісля редагування телефону John:")
        print(john_record)

        found_phone = john_record.find_phone("5555555555")
        print(
            f"\nЗнайдений телефон: "
            f"{found_phone.value if found_phone else 'не знайдено'}"
        )

    book.delete("Jane")
    print("\nПісля видалення Jane:")
    for record in book.data.values():
        print(record)


if __name__ == "__main__":
    main()

