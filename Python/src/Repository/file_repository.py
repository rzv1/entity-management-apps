from src.Domain.entities import *
from src.Repository.repository import Repo, RepoError


class FileRepositoryStudent(Repo):
    def __init__(self, file_path):
        Repo.__init__(self)
        self.__file_path = file_path
        self.LoadFromFile()

    def LoadFromFile(self):
        try:
            file = open(self.__file_path, 'r')
        except FileNotFoundError:
            raise RepoError('File error')
        for line in file:
            arg = line.strip().split(", ")
            s = Student(arg[0], arg[1], arg[2])
            self.add_item(s)
        file.close()

    def __StoreToFile(self):
        file = open(self.__file_path, 'w')
        for item in self.get_all():
            student = f"{item.getId()}, {item.getName()}, {item.getGroup()}\n"
            file.write(student)
        file.close()

    def addItem(self, item):
        self.add_item(item)
        self.__StoreToFile()

    def removeItem(self, id):
        self.remove_item(id)
        self.__StoreToFile()

    def updateItem(self, new_item):
        self.update_item(new_item)
        self.__StoreToFile()


class FileRepositoryLaboratory(Repo):
    def __init__(self, file_path):
        Repo.__init__(self)
        self.__file_path = file_path
        self.LoadFromFile()

    def LoadFromFile(self):
        try:
            file = open(self.__file_path, 'r')
        except FileNotFoundError:
            raise RepoError('File error')
        for line in file:
            arg = line.strip().split(", ")
            l = Laboratory(arg[0], arg[1], arg[2], arg[3])
            self.add_item(l)
        file.close()

    def __StoreToFile(self):
        file = open(self.__file_path, 'w')
        for item in self.get_all():
            laboratory = f"{item.getId()[0]}, {item.getId()[1]}, {item.getDescription()}, {item.getDeadline()}\n"
            file.write(laboratory)
        file.close()

    def addItem(self, item):
        self.add_item(item)
        self.__StoreToFile()

    def removeItem(self, item):
        self.remove_item(item)
        self.__StoreToFile()

    def updateItem(self, new_item):
        self.update_item(new_item)
        self.__StoreToFile()



class FileRepositoryStudentLaboratory(Repo):
    def __init__(self, file_path):
        Repo.__init__(self)
        self.__file_path = file_path
        self.LoadFromFile()

    def LoadFromFile(self):
        try:
            file = open(self.__file_path, 'r')
        except FileNotFoundError:
            raise RepoError('File error')
        for line in file:
            arg = line.strip().split(", ")
            sl = StudentLaboratory(arg[0], arg[1], arg[2], arg[3], arg[4])
            self.add_item(sl)
        file.close()

    def __StoreToFile(self):
        file = open(self.__file_path, 'w')
        for item in self.get_all():
            studentlaboratory = f"{item.getLaboratoryId()[0]}, {item.getLaboratoryId()[1]}, {item.getStudentId()}, {item.getId()}, {item.getGrade()}\n"
            file.write(studentlaboratory)
        file.close()

    def addItem(self, item):
        self.add_item(item)
        self.__StoreToFile()

    def removeItem(self, item):
        self.remove_item(item)
        self.__StoreToFile()

    def updateItem(self, new_item):
        self.update_item(new_item)
        self.__StoreToFile()