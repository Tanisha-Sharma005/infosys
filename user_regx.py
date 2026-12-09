# Task 1 : validate user inputs for age,phone numbers, and dates
import re
def validate_age(age):
    return bool(re.fullmatch(r"(?:[1-9]|[1-9]\d|1[01]\d|120)",age))

def validate_phone(phone):
    return bool(re.fullmatch(r"[6-9]\d{9}",phone))

def validate_date(date):
    return bool(re.fullmatch(r"(0[1-9]|[12])\d|3[01]-(0[1-9]|1[0-2])-\d{4}",date))


# Task 2: Extract hashtag from event descriptions
def extract_hashtags(text):
    return re.findall(r"#\w+",text)

# Testings
print("\n== Age Validation ==")

for age in ["25", "0", "150", "abc", "120"]:
    print(f"{age:>5} -> {validate_age(age)}")


print("\n== Phone Number Validation ==")

for phone in ["9876543210", "1234567890", "987654321"]:
    print(f"{phone:>12} -> {validate_phone(phone)}")


print("\n== Date Validation ==")

for date in ["01-01-2020", "31-12-2020", "32-01-2020"]:
    print(f"{date:12} -> {validate_date(date)}")


print("\n== Hashtag Extraction ==")

descriptions = "Join our #techfest2027 this weekend! learn python and # web development. #coding #programming"

print("DESCRIPTION:", descriptions)

hashtags = extract_hashtags(descriptions)

print("Extracted Hashtags:", hashtags)
print("Total Hashtags:", len(hashtags))




