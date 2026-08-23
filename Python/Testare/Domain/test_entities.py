from src.Domain.entities import *
import unittest

class EntitiesTestCase(unittest.TestCase):
    @staticmethod
    def test_student_entity():
        s = Student(1, "Andrei", 5)
        assert s.getId() == 1
        assert s.getName() == "Andrei"
        assert s.getGroup() == 5
        assert str(s) == "1. Andrei, 5"
        s.setName("George")
        assert s.getName() == "George"
        s.setGroup(6)
        assert s.getGroup() == 6
    @staticmethod
    def test_laboratory_entity():
        l = Laboratory(1, 3, "abc", "nov")
        assert l.getId() == (1, 3)
        assert l.getDeadline() == "nov"
        assert l.getDescription() == "abc"
        assert str(l) == "1.3  abc, nov"
        l.setDeadline("dec")
        assert l.getDeadline() == "dec"
        l.setDescription("ab")
        assert l.getDescription() == "ab"
    @staticmethod
    def test_studentlaboratory_entity():
        sl = StudentLaboratory(1, 5, 3, 1, "8")
        assert sl.getId() == 1
        assert sl.getStudentId() == 3
        assert sl.getLaboratoryId() == (1, 5)
        assert sl.getGrade() == "8"
        sl.setGrade("9")
        assert sl.getGrade() == "9"
    @staticmethod
    def test_studentlaboratorydto_entity():
        s = Student(1, "Andrei", 5)
        l = Laboratory(1, 3, "abc", "nov")
        sldto = StudentLaboratoryDTO(1, s, l, "8")
        assert sldto.getId() == 1
        assert sldto.getStudentName() == "Andrei"
        assert sldto.getLaboratoryId() == (1, 3)
        assert sldto.getGrade() == "8"
        assert str(sldto) == "1:3 - Andrei    Grade: 8"

def Suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(EntitiesTestCase))
    return suite