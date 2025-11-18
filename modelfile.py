import sys


class ModelFile:
    """Data Model class for file storage"""

    def __init__(self):
        self.directory = []
        try:
            myfile = open("directory.txt", "r", encoding="utf-8")
        except:
            print("Can't open DataFile")
            sys.exit()

        lines = myfile.readlines()
        for line in lines:
            line = line.strip('\n')
            fields = line.split('\t')
            person = {}
            person['familyname'] = fields[0]
            person['firstname'] = fields[1]
            person['tel'] = fields[2]
            self.directory.append(person)
        myfile.close()

    def __del__(self):
        """Destruction of the Model class"""
        try:
            myfile = open("directory.txt", "w", encoding="utf-8")
        except:
            print("Can't open DataFile")
            sys.exit()

        for person in self.directory:
            line = "\t".join([person['familyname'],
                              person['firstname'],
                              person['tel']])
            line += "\n"
            myfile.write(line)
        myfile.close()

    def search(self, name):
        """Search for persons by family name"""
        persons = []
        for person in self.directory:
            if person['familyname'].lower() == name.lower():
                persons.append(person)
        return persons

    def get_all(self):
        """Get all persons in directory"""
        return self.directory

    def add(self, familyname, firstname, tel):  # Fixed parameter order
        """Add a new person to directory"""
        person = {
            'firstname': firstname,
            'familyname': familyname,
            'tel': tel
        }
        self.directory.append(person)
