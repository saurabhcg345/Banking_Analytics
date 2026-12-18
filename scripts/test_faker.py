from faker import Faker

fake = Faker("en_IN")

print("ABC BANK - CUSTOMER DATA TEST")
print("--------------------------------")

for i in range(5):
    print("Customer Name:", fake.name())
    print("City:", fake.city())
    print("Email:", fake.email())
    print("--------------------------------")