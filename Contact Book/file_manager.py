def save_data(contacts):

    with open("Contacts.txt", "w") as file:

        for name, detail in contacts.items():

            file.write(
                f"{name}:{detail['phone_no']}:{detail['city']}\n"
            )

    print("Contacts Saved Successfully!")

def load_data():

    contacts = {}

    try:

        with open("Contacts.txt", "r") as file:

            for line in file:

                name, phone_no, city = line.strip().split(":")

                contacts[name] = {
                    "phone_no": int(phone_no),
                    "city": city
                }

    except FileNotFoundError:
        print("No Contact File Found!")

    return contacts    