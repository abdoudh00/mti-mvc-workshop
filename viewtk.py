from tkinter import Tk, Label, Button, Entry, Text, Scrollbar, Frame
from tkinter import W, E, N, S, END

from modelfile import ModelFile


class ViewTk:
    def __init__(self, controller):
        self.controller = controller
        self.master = Tk()
        self.master.title("Directory Management System")

        # Create main frame
        main_frame = Frame(self.master)
        main_frame.grid(row=0, column=0, padx=10, pady=10, sticky=(W, E, N, S))

        # Input fields - Fixed variable names and layout
        self.label_familyname = Label(main_frame, text="Family Name:")
        self.entry_familyname = Entry(main_frame, width=30)

        self.label_firstname = Label(main_frame, text="First Name:")
        self.entry_firstname = Entry(main_frame, width=30)

        self.label_tel = Label(main_frame, text="Telephone:")
        self.entry_tel = Entry(main_frame, width=30)

        # Buttons - Fixed command syntax
        self.search_button = Button(main_frame, text="Search",
                                    command=self.search_action)
        self.add_button = Button(main_frame, text="Add",
                                 command=self.add_action)
        self.all_button = Button(main_frame, text="Get All",
                                 command=self.get_all_action)
        self.clear_button = Button(main_frame, text="Clear",
                                   command=self.clear_action)

        # Output area
        self.output_label = Label(main_frame, text="Results:")
        self.output_text = Text(main_frame, height=15, width=70)

        # Scrollbar for output
        scrollbar = Scrollbar(main_frame, command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar.set)

        # LAYOUT using grid - Fixed layout
        # Row 0: Family Name
        self.label_familyname.grid(row=0, column=0, sticky=W, pady=5)
        self.entry_familyname.grid(row=0, column=1, columnspan=3, sticky=(W, E), pady=5, padx=5)

        # Row 1: First Name
        self.label_firstname.grid(row=1, column=0, sticky=W, pady=5)
        self.entry_firstname.grid(row=1, column=1, columnspan=3, sticky=(W, E), pady=5, padx=5)

        # Row 2: Telephone
        self.label_tel.grid(row=2, column=0, sticky=W, pady=5)
        self.entry_tel.grid(row=2, column=1, columnspan=3, sticky=(W, E), pady=5, padx=5)

        # Row 3: Buttons - Fixed grid positions
        self.search_button.grid(row=3, column=0, pady=10, padx=5, sticky=W)
        self.add_button.grid(row=3, column=1, pady=10, padx=5)
        self.all_button.grid(row=3, column=2, pady=10, padx=5)
        self.clear_button.grid(row=3, column=3, pady=10, padx=5, sticky=E)

        # Row 4-5: Output
        self.output_label.grid(row=4, column=0, sticky=W, pady=(10, 0))
        self.output_text.grid(row=5, column=0, columnspan=4, sticky=(W, E, N, S), pady=5)
        scrollbar.grid(row=5, column=4, sticky=(N, S), pady=5)

        # Configure grid weights for resizing
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(5, weight=1)
        self.master.columnconfigure(0, weight=1)
        self.master.rowconfigure(0, weight=1)

    def search_action(self):
        familyname = self.entry_familyname.get()
        if familyname:
            self.controller.search(familyname)
        else:
            self.display_message("Please enter a family name to search")

    def add_action(self):
        familyname = self.entry_familyname.get()
        firstname = self.entry_firstname.get()
        tel = self.entry_tel.get()

        if familyname and firstname and tel:
            self.controller.add(familyname, firstname, tel)
            self.clear_entries()
        else:
            self.display_message("Please fill all fields")

    def get_all_action(self):
        self.controller.get_all()

    def clear_action(self):
        self.clear_entries()
        self.clear_output()

    def clear_entries(self):
        self.entry_familyname.delete(0, END)
        self.entry_firstname.delete(0, END)
        self.entry_tel.delete(0, END)

    def clear_output(self):
        self.output_text.delete(1.0, END)

    def display_results(self, persons):
        self.clear_output()
        if not persons:
            self.output_text.insert(END, "No persons found.")
            return

        self.output_text.insert(END, f"{len(persons)} person(s) found:\n\n")
        for person in persons:
            line = f"Family: {person['familyname']}, First: {person['firstname']}, Tel: {person['tel']}\n"
            self.output_text.insert(END, line)

    def display_message(self, message):
        self.clear_output()
        self.output_text.insert(END, message)

    def run(self):
        self.master.mainloop()


class ControllerTk:
    def __init__(self):
        self.data_model = ModelFile()
        self.view = ViewTk(self)

    def search(self, familyname):
        persons = self.data_model.search(familyname)
        self.view.display_results(persons)

    def add(self, familyname, firstname, tel):
        person = self.data_model.add(familyname, firstname, tel)
        self.view.display_message(f"Successfully added: {person['firstname']} {person['familyname']} - {person['tel']}")

    def get_all(self):
        persons = self.data_model.get_all()
        self.view.display_results(persons)


if __name__ == '__main__':
    app = ControllerTk()
    app.view.run()