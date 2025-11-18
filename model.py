
class Model:
     def __init__(self):
        self.directory = [
            {"firstname": 'Ahmed', "familyname": 'Mahdi', 'tel': '07546373748'},
            {"firstname": 'Mouhamed', "familyname": 'Mahdi', 'tel': '07876373748'},
            {"firstname": 'Mounir', "familyname": 'Katibi', 'tel': '07546653748'},
        ]
    def search(self, nom):
        persons = []
        for person in self.directory:
            if person['familyname'].lower() == nom.lower():
                persons.append(person)
        return persons
    def get_all(self):
        persons = []
        for person in self.directory:
            persons.append(person)
        return persons

    def add(self, firstname, familyname, tel):
        person = {}
        person['firstname'] = firstname
        person['familyname'] = familyname
        person['tel'] = tel
        self.directory.append(person)