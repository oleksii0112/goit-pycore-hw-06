from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    # реалізація класу
		pass

class Phone(Field):
    def __init__(self,value):
        if not value.isdigit() or len(value) !=10:
            raise ValueError("Phone number must contain exactly 10 digits")
        super().__init__(value)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, value):
        phone = Phone(value)
        self.phones.append(phone)
    
    def remove_phone(self,value):
        for phone in self.phones:
            if phone.value == value:
                self.phones.remove(phone)
                break
                
    def edit_phone (self, old_value, new_value):
        for phone in self.phones:
            if phone.value == old_value:
                phone.value = new_value
    

    def find_phone(self, value):
        for phone in self.phones:
            if phone.value == value:
                return phone
        return None     

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):

    def add_record(self, record):
        self.data[record.name.value.lower()] = record
    
    def find(self, name):
        key = name.lower()
        return self.data.get(key)
    
    def delete(self, name):
        key = name.lower()
        if key in self.data:
            del self.data[key]


