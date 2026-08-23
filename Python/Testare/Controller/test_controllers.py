from src.Controller.controllers import *
from src.Domain.validators import *
from src.Repository.file_repository import *
from src.Repository.repository import *
from Testare.test_fileRepo.utils import *
import unittest
import tempfile


class TestController(unittest.TestCase):
    def setUp(self):
        srepo = FileRepositoryStudent(self.createTempFile())
        lrepo = FileRepositoryLaboratory(self.createTempFile())
        slrepo = FileRepositoryStudentLaboratory(self.createTempFile())
        studentsFilePath = "./test_fileRepo/student.txt"
        laboratoriesFilePath = "./test_fileRepo/laboratory.txt"
        studentlaboratoriesFilePath = "./test_fileRepo/studentlaboratory.txt"
        sv = StudentValidator()
        lv = LaboratoryValidator()
        slv = StudentLaboratoryValidator(srepo, lrepo)
        self.__srepo = srepo
        self.__lrepo = lrepo
        self.__slrepo = slrepo
        self.__sc = StudentController(sv, srepo)
        self.__lc = LaboratoryController(lv, lrepo)
        self.__slc = StudentLaboratoryController(slv, srepo, lrepo, slrepo)
        self.__fileTesting = Utils(studentsFilePath, laboratoriesFilePath, studentlaboratoriesFilePath, srepo, lrepo, slrepo)

    @staticmethod
    def createTempFile():
        tempFile = tempfile.NamedTemporaryFile(delete=False)
        tempFilePath = tempFile.name
        tempFile.close()
        return tempFilePath

    def test_student_controller(self):
        self.__sc.add( 1, "Andrei", 10)
        self.assertRaises(RepoError, self.__sc.add,  1, "Andrei", 20)
        self.assertRaises(ValidationError, self.__sc.add, 5, "", -2)

        self.__sc.update(1, "Marius", 5)
        self.assertEqual(self.__sc.list()[0].getName(), "Marius")
        self.assertEqual(self.__sc.list()[0].getGroup(), 5)
        self.assertRaises(ValidationError, self.__sc.update, -10, "", -200)
        self.assertEqual(len(self.__sc.list()), 1)

        self.assertRaises(RepoError, self.__sc.remove, -1)
        self.__sc.remove(1)
        self.assertEqual(len(self.__sc.list()), 0)

        for i in range(100):
            self.__sc.generateRandom()
        self.assertEqual(len(self.__sc.list()), 100)


    def test_laboratory_controller(self):
        self.__lc.add(1, 5, "abc", "dec")

        self.assertRaises(ValidationError, self.__lc.add, -2, -10, "", "")
        self.assertRaises(ValidationError, self.__lc.update, 1, 5, "", "")

        self.__lc.update(1, 5, "test1", "test2")
        self.assertEqual(len(self.__lc.list()), 1)

        self.assertRaises(RepoError, self.__lc.remove, 5, 1)
        self.__lc.remove(1, 5)

        self.assertEqual(len(self.__lc.list()), 0)

    def test_studentlaboratory_controller(self):
        self.__sc.add(100, "Andrei", 10)
        self.__lc.add(10, 5, "abc", "dec")
        self.__slc.add(100, (10,5), 3)
        self.assertRaises(ValidationError, self.__slc.add, 20, (20, 30), 3)
        self.__slc.grade(3, "8")
        self.assertRaises(ValidationError, self.__slc.grade, 3, "20")
        self.assertRaises(RepoError, self.__slc.remove, 5)
        self.__slc.remove(3)
        self.assertEqual(len(self.__slc.list()), 0)

        #Loading from file
        self.__fileTesting.loadStudents()
        self.__fileTesting.loadLaboratories()
        self.__fileTesting.loadStudentLaboratories()


        l = self.__slc.sortByGrade((1, 1))
        self.assertEqual(l[0].getGrade(), "10")
        self.assertEqual(l[1].getGrade(), "8")
        self.assertEqual(l[2].getGrade(), "7")
        self.assertEqual(l[3].getGrade(), "5")

        l = self.__slc.sortByName((1, 1))
        self.assertEqual(l[0].getStudentName(), "Adrian")
        self.assertEqual(l[1].getStudentName(), "Andrei")
        self.assertEqual(l[2].getStudentName(), "Cosbuc")
        self.assertEqual(l[3].getStudentName(), "Marcel")

        l = self.__slc.lessThan5Data()
        self.assertEqual(l[0][0], "Iulian")
        self.assertEqual(l[0][1], "4")

def Suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestController))
    return suite