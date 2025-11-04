import csv
import re

def normal_phone(phone):
    if not phone or not phone.strip():
        return ''
    extension_match = re.search(r'доб\.?\s*(\d+)', phone, re.IGNORECASE)
    extension = extension_match.group(1) if extension_match else ''
    digits_only = re.sub(r'\D', '', phone)
    if len(digits_only) >= 10:
        main_digits = digits_only[-10:]
    else:
        return phone.strip()
    formatted = f"+7({main_digits[:3]}){main_digits[3:6]}-{main_digits[6:8]}-{main_digits[8:10]}"
    if extension:
        formatted += f" доб.{extension}"
    return formatted

with open('phonebook_raw.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.reader(f))
header = rows[0]
processed_rows = []
merged_records = {}
for row in rows[1:]:
    fio_parts = []
    for i in range(3):
        if row[i].strip():
            fio_parts.append(row[i].strip())
    full_fio = ' '.join(fio_parts)
    split_fio = full_fio.split(' ')
    if len(split_fio) >= 3:
        lastname, firstname, surname = split_fio[0], split_fio[1], ' '.join(split_fio[2:])
    elif len(split_fio) == 2:
        lastname, firstname, surname = split_fio[0], split_fio[1], ''
    elif len(split_fio) == 1:
        lastname, firstname, surname = split_fio[0], '', ''
    else:
        lastname, firstname, surname = '', '', ''

    phone = normal_phone(row[5])
    merge_key = (lastname, firstname)
    new_record = {
        'lastname': lastname,
        'firstname': firstname,
        'surname': surname,
        'organization': row[3],
        'position': row[4],
        'phone': phone,
        'email': row[6]
    }
    if merge_key in merged_records:
        existing = merged_records[merge_key]
        for field in ['surname', 'organization', 'position', 'phone', 'email']:
            if not existing[field] and new_record[field]:
                existing[field] = new_record[field]
            elif field == 'surname' and existing[field] != new_record[field] and new_record[field]:
                if existing[field] and new_record[field] not in existing[field]:
                    existing[field] += ' ' + new_record[field]
    else:
        merged_records[merge_key] = new_record
result_rows = [header]
for record in merged_records.values():
    result_rows.append([
        record['lastname'],
        record['firstname'],
        record['surname'],
        record['organization'],
        record['position'],
        record['phone'],
        record['email']
    ])
print("Отформатированные данные:")
print("=" * 100)
print(f"{'Фамилия':<12} {'Имя':<12} {'Отчество':<15} {'Организация':<10} {'Телефон':<25} {'Email':<20}")
print("-" * 100)
for row in result_rows[1:]:
    print(f"{row[0]:<12} {row[1]:<12} {row[2]:<15} {row[3]:<10} {row[5]:<25} {row[6]:<20}")
with open('phonebook_processed.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(result_rows)