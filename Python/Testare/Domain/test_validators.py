from src.Domain.validators import *
from src.Repository.repository import *
from src.Domain.entities import *
import unittest


class ValidatorsTestCase(unittest.TestCase):
    def setUp(self):
        self.__sv = StudentValidator()
        self.__lv = LaboratoryValidator()
        self.__sr = Repo()
        self.__lr = Repo()
        self.__slr = Repo()
        self.__slv = StudentLaboratoryValidator(self.__sr, self.__lr)

    def test_student_validator(self):
        s = Student("1", "John", "5")
        self.__sv.validate(s)
        s = Student("-5", "", "-299")
        try:
            self.__sv.validate(s)
        except ValidationError as ve:
            assert str(ve) == "id student invalid!\nnume student invalid!\ngrup student invalid!\n"


    def test_laboratory_validator(self):
        l = Laboratory("1", "3", "abc", "nov")
        self.__lv.validate(l)
        l = Laboratory("-5", "-16", "", "")
        try:
            self.__lv.validate(l)
        except ValidationError as ve:
            assert str(ve) == "numar laborator invalid!\nnumar problema invalid!\ndescriere invalida!\ndeadline invalid!\n"

    def test_studentlaboratory_validator(self):
        s = Student("1", "Andrei", "5")
        l = Laboratory("1", "3", "abc", "nov")
        self.__sr.add_item(s)
        self.__lr.add_item(l)
        sl = StudentLaboratory("1", "3", "1", "3", "8")
        self.__slv.validate(sl)
        sl = StudentLaboratory("1", "2", "3", "4.5", "20")
        try:
            self.__slv.validate(sl)
        except ValidationError as ve:
            assert str(ve) == "id student invalid!\nid laborator invalid!\nid invalid!\nnota invalida!\n"

def Suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(ValidatorsTestCase))
    return suite