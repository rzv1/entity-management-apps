from src.Domain.entities import *

class Utils:
    def __init__(self, sfilePath, lfilePath, slfilePath, srepo, lrepo, slrepo):
        self.sfilePath = sfilePath
        self.lfilePath = lfilePath
        self.slfilePath = slfilePath
        self.srepo = srepo
        self.lrepo = lrepo
        self.slrepo = slrepo

    def loadStudents(self):
        with open(self.sfilePath) as file:
            for line in file.readlines():
                arg = line.strip().split(", ")
                s = Student(int(arg[0]), arg[1], int(arg[2]))
                self.srepo.addItem(s)

    def loadLaboratories(self):
        with open(self.lfilePath) as file:
            for line in file.readlines():
                arg = line.strip().split(", ")
                l = Laboratory(int(arg[0]), int(arg[1]), arg[2], arg[3])
                self.lrepo.addItem(l)

    def loadStudentLaboratories(self):
        with open(self.slfilePath) as file:
            for line in file.readlines():
                arg = line.strip().split(", ")
                sl = StudentLaboratory(int(arg[0]), int(arg[1]), int(arg[2]), int(arg[3]), arg[4])
                self.slrepo.addItem(sl)