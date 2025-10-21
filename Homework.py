from pprint import pprint
import csv
import re


def normalize_phone(match):
    code = match[2]
    part1, part2, part3 = match[3], match[4], match[5]
    add_number = match[7]
    phone = f"+7({code}){part1}-{part2}-{part3}"
    if add_number:
        phone += f" доб.{add_number}"
    return phone


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# Задание 1
normalized_contacts = []
for contact in contacts_list:
    full_name = " ".join(contact[:3]).split()
    while len(full_name) < 3:
        full_name.append("")
    lastname, firstname, surname = full_name[:3]
    new_contact = [lastname, firstname, surname] + contact[3:]
    normalized_contacts.append(new_contact)

# Задание 2
pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[-\s]?(\d{3})[-\s]?(\d{2})[-\s]?(\d{2})(?:\s*\(?(доб\.?)\s*(\d+)\)?)?"
pattern_comp = re.compile(pattern)

for contact in normalized_contacts:
    contact[5] = re.sub(pattern_comp, normalize_phone, contact[5])

# Задание 3
merged_contacts = {}
for contact in normalized_contacts:
    lastname, firstname = contact[0], contact[1]
    key = (lastname, firstname)
    if key not in merged_contacts:
        merged_contacts[key] = contact
    else:
        existing = merged_contacts[key]
        merged_contacts[key] = [e if e else c for e, c in zip(existing, contact)]

final_contacts = list(merged_contacts.values())

# Сохраняем
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter=",")
    writer.writerows(final_contacts)

pprint(final_contacts)