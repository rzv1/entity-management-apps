from src.Repository.repository import RepoError


class ValidationError(Exception):
    pass

class StudentValidator:
    @staticmethod
    def validate(student):
        """
        Validam atributele unei entitati student
        :param student: obiect
        :return: -
        :raises: ValidationError
        """
        erori = ""
        try:
            ids = int(student.getId())
            if ids < 0:
                raise ValueError
        except ValueError:
            erori += "id student invalid!\n"


        if student.getName() == "":
            erori += "nume student invalid!\n"

        try:
            group = int(student.getGroup())
            if group < 0:
                raise ValueError
        except ValueError:
            erori += "grup student invalid!\n"

        if len(erori) > 0:
            raise ValidationError(erori)


class LaboratoryValidator:
    @staticmethod
    def validate(laboratory):
        """
        Validam atributele unei entitati laboratory
        :param laboratory: obiect
        :return: -
        :raises: ValidationError
        """
        erori = ""
        try:
            numar_laborator = int(laboratory.getId()[0])
            if numar_laborator < 0:
                raise ValueError
        except ValueError:
            erori += "numar laborator invalid!\n"

        try:
            numar_problema = int(laboratory.getId()[1])
            if numar_problema < 0:
                raise ValueError
        except ValueError:
            erori += "numar problema invalid!\n"

        if laboratory.getDescription() == "":
            erori += "descriere invalida!\n"
        if laboratory.getDeadline() == "":
            erori += "deadline invalid!\n"
        if len(erori) > 0:
            raise ValidationError(erori)

class StudentLaboratoryValidator:
    def __init__(self, student_repo, laboratory_repo):
        self.__student_repo = student_repo
        self.__laboratory_repo = laboratory_repo

    def validate(self, sl):
        """
        Validam atributele unei entitati student laboratory
        :param sl: obiect
        :return: -
        :raises: ValidationError
        """
        erori = ""
        try:
            self.__student_repo.find_by_id(sl.getStudentId())
        except RepoError:
            erori += "id student invalid!\n"
        try:
            self.__laboratory_repo.find_by_id(sl.getLaboratoryId())
        except RepoError:
            erori += "id laborator invalid!\n"
        try:
            idsl = int(sl.getId())
            if idsl < 0:
                raise ValueError
        except ValueError:
            erori += "id invalid!\n"
        if sl.getGrade() != "not graded":
            if sl.getGrade() not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
                erori += "nota invalida!\n"
        if len(erori) > 0:
            raise ValidationError(erori)
