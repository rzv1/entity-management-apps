from src.Domain.entities import *
from src.Sortari.quick_sort import QuickSort
from src.Sortari.gnome_sort import GnomeSort
import random
import string

from src.Repository.repository import RepoError


class StudentController:
    def __init__(self, validator, repository):
        self.__sv = validator
        self.__repo = repository

    def add(self, id, name, group):
        """
        Adauga un student in repo.
        :param id: str
        :param name: str
        :param group: str
        :return: -
        """
        s = Student(id, name, group)
        self.__sv.validate(s)
        self.__repo.addItem(s)

    def remove(self, id):
        """
        Sterge un student din repo.
        :param id: str
        :return: -
        """
        self.__repo.removeItem(id)

    def update(self, id, name, group):
        """
        Actualizeaza un student in repo.
        :param id: str
        :param name: str
        :param group: str
        :return: -
        """
        student = Student(id, name, group)
        self.__sv.validate(student)
        self.__repo.updateItem(student)

    def list(self):
        """
        Returneaza toate obiectele din repo.
        :return: lista de studenti
        """
        return self.__repo.get_all()

    def generateRandom(self):
        """
        Genreaza un student cu atribute aleatorii, recursiv pentru a sari peste cazul in care id-ul exista deja.
        :return: student-ul creat
        """
        try:
            name_lenght = random.randint(5, 10)
            name = ''.join(random.choices(string.ascii_letters, k=name_lenght))
            group = str(random.randint(1, 19))
            id = str(random.randint(1, 1000))
            self.add(id, name, group)
            s = Student(id, name, group)
            return s
        except RepoError:
                self.generateRandom()

    # def generateRandom(self):
    #     name_lenght = random.randint(5, 10)
    #     name = ''.join(random.choices(string.ascii_letters, k=name_lenght))
    #     group = random.randint(1, 19)
    #     while True:
    #         try:
    #             id = random.randint(1, 1000)
    #             self.add(id, name, group)
    #             s = Student(id, name, group)
    #             return s
    #         except RepoError:
    #             continue

class LaboratoryController:
    def __init__(self, validator, repository):
        self.__lv = validator
        self.__repo = repository

    def add(self, lab_number, prob_number, description, deadline):
        """
        Adauga un laborator validat in repo
        :param lab_number: str
        :param prob_number: str
        :param description: str
        :param deadline: str
        :return: -
        """
        l = Laboratory(lab_number, prob_number, description, deadline)
        self.__lv.validate(l)
        self.__repo.addItem(l)

    def remove(self, lab_number, prob_number):
        """
        Sterge un laborator din repo
        :param lab_number: str
        :param prob_number: str
        :return: -
        """
        id_ = (lab_number, prob_number)
        self.__repo.removeItem(id_)

    def update(self, lab_number, prob_number, description, deadline):
        """
        Actualizeaza un student in repo.
        :param lab_number: str
        :param prob_number: str
        :param description: str
        :param deadline: str
        :return: -
        """
        l = Laboratory(lab_number, prob_number, description, deadline)
        self.__lv.validate(l)
        self.__repo.updateItem(l)

    def list(self):
        """
        Da mai departe toate elementele din repo.
        :return: lista de obiecte
        """
        return self.__repo.get_all()

class StudentLaboratoryController:
    def __init__(self, validator, student_repository, laboratory_repository, repository):
        self.__slv = validator
        self.__srepo = student_repository
        self.__lrepo = laboratory_repository
        self.__repo = repository

    def add(self, student_id, laboratory_id, id):
        """
        Adauga o asociere in repo
        :param student_id: str
        :param laboratory_id: str
        :param id: str
        :return: -
        """
        sl = StudentLaboratory(laboratory_id[0], laboratory_id[1], student_id, id, "not graded")
        self.__slv.validate(sl)
        self.__repo.addItem(sl)

    def grade(self, id, grade):
        """
        Da o nota asocierii
        :param id: str
        :param grade: str
        :return: -
        """
        sl = self.__repo.find_by_id(id)
        sl.setGrade(grade)
        self.__slv.validate(sl)
        self.__repo.updateItem(sl)

    def remove(self, id):
        """
        Sterge o asociere din repo.
        :param id: str
        :return: -
        """
        self.__repo.removeItem(id)

    def list(self):
        """
        Da mai departe toate elementele din repo.
        :return: lista de asocieri
        """
        return self.__repo.get_all()

    def generate_dto(self, item):
        """
        Genereaza un dto pentru asociere
        :param item: o asociere
        :return: dto-ul
        """
        student_id = item.getStudentId()
        laboratory_id = item.getLaboratoryId()
        sl_id = item.getId()
        grade = item.getGrade()
        student = self.__srepo.find_by_id(student_id)
        laboratory = self.__lrepo.find_by_id(laboratory_id)
        dto = StudentLaboratoryDTO(sl_id, student, laboratory, grade)
        return dto

    def getAllByLaboratoryId(self, laboratory_id, items=None, index=0, l=None):
        """
        Functia adauga in lista l asocierile care cuprind laboratorul cu id-ul dat.
        :param laboratory_id: str
        :param items: lista cu asocieri
        :param index: index in lista cu asocieri
        :param l: lista ce urmeaza sa fie determinata
        :return: lista l
        """
        if items is None:
            items = self.__repo.get_all()
        if l is None:
            l = []
        if index >= len(items):
            return l
        if items[index].getLaboratoryId() == laboratory_id:
            l.append(self.generate_dto(items[index]))
        return self.getAllByLaboratoryId(laboratory_id, items, index + 1, l)

    # def getAllLaboratoryId(self, laboratory_id):
    #     l = []
    #     for item in self.__repo.get_all():
    #         if item.getLaboratoryId() == laboratory_id:
    #             l.append(self.generate_dto(item))
    #     return l

    def sortByName(self, laboratory_id):
        """
        Functia sorteaza dupa numele studentilor lista de asocieri
        :param laboratory_id: id laborator
        :return: lista sortata
        """
        l = self.getAllByLaboratoryId(laboratory_id)
        qs = QuickSort(key=lambda asociere: asociere.getStudentName())
        l = qs.sort(l)
        return l

    def sortByGrade(self, laboratory_id):
        """
        Functia sorteaza dupa nota studentilor lista de asocieri
        :param laboratory_id: id laborator
        :return: lista sortata
        """
        l = self.getAllByLaboratoryId(laboratory_id)
        gs = GnomeSort(key=lambda asociere: int(asociere.getGrade()), reverse=True)
        l = gs.sort(l)
        return l

    def lessThan5(self):
        """
        Functia ia fiecare atribuire student-laborator si gaseste pentru fiecare student notele la toate laboratoarele la care acestia au fost notati, apoi calculeaza media si returneaza o lista ce cuprinde id-urile studentilor care au media sub 5
        :return: o lista ce cuprinde id-urile studentilor care au media sub 5
        """
        l = {}
        lessThan5 = []
        for item in self.__repo.get_all():
            id = item.getStudentId()
            grade = item.getGrade().strip('"')
            if grade.isdigit():
                grade = int(grade)
                if id in l:
                    l[id][0] += grade
                    l[id][1] += 1
                else:
                    l[id] = [grade, 1, item.getId()]
        for student in l:
            if float(l[student][0] / l[student][1]) < 5:
                lessThan5.append(l[student][2])
        return lessThan5

    def lessThan5Data(self):
        """
        Functia transforma id-urile in nume si nota, pregatind astfel datele pentru afisare.
        Complexitate: O(n) , unde n = lungime lista "lessThan5"
        :return: o lista
        """
        lessThan5 = self.lessThan5()
        lessThan5Data = []
        for id in lessThan5:
            sl = self.__repo.find_by_id(id)
            s = self.__srepo.find_by_id(sl.getStudentId())
            grade = sl.getGrade()
            lessThan5Data.append([s.getName(), grade])
        return lessThan5Data