class View:
    def __init__(self):
        pass

    def input_search(self):  # Renamed to avoid conflict
        print("Finding a phone")
        name = input("Give a family name: ")
        return name

    def output(self, persons):
        print("\nList of found names")
        print("%d people found" % len(persons))
        for person in persons:
            print(person["familyname"], person["firstname"], person["tel"])

    def input_add(self):
        """Get data from the user to add a person"""
        print("Add a person")
        familyname = input("Give a family name: ")
        firstname = input("Give a firstname: ")
        tel = input("Give a telephone number: ")
        return (familyname, firstname, tel)  # Fixed order to match Model
