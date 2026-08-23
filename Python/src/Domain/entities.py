class Student:
    """
    clasa pentru entitatea student
    """
    def __init__(self, id, name, group):
        self.__id = id
        self.__name = name
        self.__group = group

    def getId(self):
        return self.__id
    def getName(self):
        return self.__name
    def getGroup(self):
        return self.__group
    def setName(self, name):
        self.__name = name
    def setGroup(self, group):
        self.__group = group

    def __str__(self):
        return f"{self.__id}. {self.__name}, {self.__group}"

class Laboratory:
    """
    clasa pentru entitatea laboratory
    """
    def __init__(self, laboratory_number, problem_number, description, deadline):
        self.__laboratory_number = laboratory_number
        self.__problem_number = problem_number
        self.__description = description
        self.__deadline = deadline

    def getId(self):
        id = (self.__laboratory_number, self.__problem_number)
        return id
    def getDescription(self):
        return self.__description
    def getDeadline(self):
        return self.__deadline
    def setDescription(self, description):
        self.__description = description
    def setDeadline(self, deadline):
        self.__deadline = deadline

    def __str__(self):
        return f"{self.__laboratory_number}.{self.__problem_number}  {self.__description}, {self.__deadline}"

class StudentLaboratory:
    """
    clasa pentru entitatea student laboratory
    """
    def __init__(self, laboratory_number, problem_number, student_id, id, grade):
        self.__laboratory_id = (laboratory_number, problem_number)
        self.__student_id = student_id
        self.__id = id
        self.__grade = grade

    def getId(self):
        return self.__id
    def getGrade(self):
        return self.__grade
    def getLaboratoryId(self):
        return self.__laboratory_id
    def getStudentId(self):
        return self.__student_id
    def setGrade(self, grade):
        self.__grade = grade

class StudentLaboratoryDTO:
    """
    clasa pentru entitatea student laboratory dto
    """
    def __init__(self, id, student, laboratory, grade):
        self.__id = id
        self.__student_name = student.getName()
        self.__laboratory_id = laboratory.getId()
        self.__grade = grade

    def getId(self):
        return self.__id
    def getStudentName(self):
        return self.__student_name
    def getLaboratoryId(self):
        return self.__laboratory_id
    def getGrade(self):
        return self.__grade

    def __str__(self):
        return f"{self.__laboratory_id[0]}:{self.__laboratory_id[1]} - {self.__student_name}    Grade: {self.__grade}"