from model import model
from view import view
class controller:
    def __init__(self):

        self.data_model = model()
        self.viewer = view()
    def search(self):
        name = self.viewer.input()
        persons = self.data_model.search(name)
        self.viewer.output(persons)
    def show_all(self):
        persons = self.data_model.get_all()
        self.viewer.output(persons)
    def add(self):
        name, firstname, tel = self.viewer.input_add()
        self.data_model.add(name, firstname, tel)
        persons = self.data_model.get_all()
        self.viewer.output(persons)