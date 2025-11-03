import re
from cli_bot import AddressBook, Record, Phone


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            msg = str(e)
            if msg == "duplicate":
                return "This name is already used, change or add some symbols!"
            return "Invalid format! Usage: add [name] [phone]"
        except KeyError as e:
            name = e.args[0] if e.args else ""
            if name:
                return (f"There is no contact with name {name}.\nIf you want to add - type 'add [name] [number]'")
            return "This contact does not exist."
        except IndexError:
            return "The command format is 'add [name] [phone]'"
    return inner

def parse_input(user_input: str):
    inputs = user_input.strip().split()
    if not inputs:
        return "", []
    cmd, *args = inputs
    cmd = re.sub(r"[^a-z]","",cmd.lower())
    return cmd, args

@input_error
def add_contact(args, contacts):
    if len(args) != 2:
        raise ValueError
    name, phone = args
    if contacts.find(name):
        raise ValueError("duplicate")
    record = Record(name)
    record.add_phone(phone)
    contacts.add_record(record)
    return "Contact added"
    
@input_error    
def change_contact(args, contacts):
    if len(args) != 2:
        raise ValueError
    name, new_phone = args
    record = contacts.find(name)
    if not record:
        raise KeyError(name)
    if record.phones:
        record.edit_phone(record.phones[0].value, new_phone)
    else:
        record.add_phone(new_phone)
    return f"Contact {record.name.value} updated"
    
def show_all(args, contacts):
    if not contacts:
        return "No contacts found."
    lines = []
    for i in sorted(contacts.keys()):
        record = contacts.data[i]
        phones = ', '.join(p.value for p in record.phones)
        lines.append(f"{record.name.value}: {phones}")
    return "\n".join(lines)

@input_error
def show_phone(args, contacts):
    if len(args) != 1:
        raise IndexError
    name = args[0]
    record = contacts.find(name)
    if not record:
        raise KeyError(name)
    phones = ', '.join(p.value for p in record.phones)
    return f"{record.name.value}`s number(s): {phones}"

def main():
    contacts = AddressBook()
    print ("Welcome to the assistant bot! Type 'hello' to continue, 'exit/close' to exit")
    while True:
        user_input = input("Input a command: ")
        exit_cmd = ["exit", "close"]
        command, args = parse_input(user_input)
        if command in exit_cmd:
           print("Good bye!")
           break
        elif command == "hello":
            print("How can I help you? You can 'add', 'change' contacts, see 'all' contacts, or 'phone' of specific contact")
        elif command == "add":
            print (add_contact(args, contacts))
        elif command == "change":
            print (change_contact(args, contacts))
        elif command == "all":
            print (show_all(args,contacts))
        elif command == "phone":
            print (show_phone(args, contacts ))
        elif command == "":
            continue
        else:
            print("Invalid command.")    

if __name__ == "__main__":
    main()