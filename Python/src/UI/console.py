from src.Domain.validators import ValidationError
from src.Repository.repository import RepoError


class Console:
    def __init__(self, sc, lc, slc):
        self.__sc = sc
        self.__lc = lc
        self.__slc = slc

    def __list_student(self):
        """
        Afiseaza lista de studenti
        :return: -
        """
        for e in self.__sc.list():
            print(e)

    def __add_student(self):
        """
        Cere user input pentru a efectua adaugarea
        :return:
        """
        id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        group = input("Enter Student Group: ")
        self.__sc.add(id, name, group)

    def __add_random_student(self):
        """
        Adauga un student random.
        :return:
        """
        s = self.__sc.generateRandom()
        print(f"S-a generat studentul:\n {s}")

    def __remove_student(self):
        """
        Sterge un student dupa user input
        :return: -
        """
        self.__sc.list()
        id = input("Enter Student ID: ")
        self.__sc.remove(id)

    def __update_student(self):
        self.__sc.list_student()
        id = input("Enter Student ID: ")
        name = input("Enter new Student Name: ")
        group = input("Enter new Student Group: ")
        self.__sc.update(id, name, group)

    def __list_laboratory(self):
        for e in self.__lc.list():
            print(e)

    def __add_laboratory(self):
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        description = input("Enter Description: ")
        deadline = input("Enter Deadline: ")
        self.__lc.add(laboratory_number, problem_number, description, deadline)

    def __remove_laboratory(self):
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        id_ = (laboratory_number, problem_number)
        self.__lc.delete(id_)

    def __update_laboratory(self):
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        description = input("Enter new Description: ")
        deadline = input("Enter new Deadline: ")
        self.__lc.update(laboratory_number, problem_number, description, deadline)

    def __assign_student(self):
        self.__list_student()
        print()
        self.__list_laboratory()
        print()
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        student_id = input("Enter Student ID: ")
        id = input("Enter ID:")
        self.__slc.add(student_id, (laboratory_number, problem_number), id)

    def __grade_student(self):
        id = input("Enter ID:")
        grade = input("Enter Grade: ")
        self.__slc.grade(id, grade)

    def __sortByName(self):
        self.__list_laboratory()
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        for item in self.__slc.sortByName((laboratory_number, problem_number)):
            print(item)

    def __sortByGrade(self):
        self.__list_laboratory()
        laboratory_number = input("Enter Laboratory Number: ")
        problem_number = input("Enter Problem Number: ")
        for item in self.__slc.sortByGrade((laboratory_number, problem_number)):
            print(item)

    def __lessThan5(self):
        for item in self.__slc.lessThan5Data():
            print(f"{item[0]} - {item[1]}")

    def run(self):
        while True:
            print("----Meniu----\n"
                  "1. Gestionare Studenti\n"
                  "2. Gestionare Laboratoare\n"
                  "3. Gestionare Studenti-Laboratoare\n"
                  "4. Exit\n")
            comanda = input(">>>")
            try:
                if comanda == "1":
                    print("----Gestionare Studenti----\n"
                          "1. Adaugare student\n"
                          "2. Adaugare student random\n"
                          "3. Stergere student\n"
                          "4. Actualizare student\n"
                          "5. Listare studenti\n")
                    comanda1 = input(">>>")
                    if comanda1 == "1":
                        self.__add_student()
                    elif comanda1 == "2":
                        self.__add_random_student()
                    elif comanda1 == "3":
                        self.__remove_student()
                    elif comanda1 == "4":
                        self.__update_student()
                    elif comanda1 == "5":
                        self.__list_student()
                    else:
                        break
                elif comanda == "2":
                    print("----Gestionare Laboratoare----\n"
                          "1. Adaugare laborator\n"
                          "2. Stergere laborator\n"
                          "3. Actualizare laborator\n"
                          "4. Listare laborator\n")
                    comanda2 = input(">>>")
                    if comanda2 == "1":
                        self.__add_laboratory()
                    elif comanda2 == "2":
                        self.__remove_laboratory()
                    elif comanda2 == "3":
                        self.__update_laboratory()
                    elif comanda2 == "4":
                        self.__list_laboratory()
                    else:
                        break
                elif comanda == "3":
                    print("----Gestionare Studenti-Laboratoare----\n"
                          "1. Asignare\n"
                          "2. Notare\n"
                          "3. Listare studenti dupa nume\n"
                          "4. Listare studenti dupa nota\n"
                          "5. Listare studenti M < 5\n")
                    comanda3 = input(">>>")
                    if comanda3 == "1":
                        self.__assign_student()
                    elif comanda3 == "2":
                        self.__grade_student()
                    elif comanda3 == "3":
                        self.__sortByName()
                    elif comanda3 == "4":
                        self.__sortByGrade()
                    elif comanda3 == "5":
                        self.__lessThan5()
                elif comanda == "4":
                    break
            except RepoError as re:
                print(f"RepoError:\n {re}")
            except ValidationError as ve:
                print(f"ValidationError:\n {ve}")