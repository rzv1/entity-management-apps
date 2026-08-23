import unittest
import tempfile

from src.Repository.file_repository import *


class FileRepositoryTestCase(unittest.TestCase):
    def setUp(self):
        self.__sr = FileRepositoryStudent(self.createTempFile())
        self.__lr = FileRepositoryLaboratory(self.createTempFile())
        self.__slr = FileRepositoryStudentLaboratory(self.createTempFile())

    @staticmethod
    def createTempFile():
        tempFile = tempfile.NamedTemporaryFile(delete=False)
        tempFilePath = tempFile.name
        tempFile.close()
        return tempFilePath


    def test_filerepo_student(self):
        s = Student(10, "John", 15)
        self.__sr.addItem(s)
        self.assertEqual(self.__sr.size(), 1)
        s = Student(10, "Marcel", 5)
        self.__sr.updateItem(s)
        self.assertEqual(self.__sr.get_all()[0].getName(), "Marcel")
        self.__sr.removeItem(s.getId())
        self.assertEqual(self.__sr.size(), 0)
        self.__sr.addItem(s)
        try:
            self.__sr.LoadFromFile()
        except RepoError:
            assert True
        try:
            self.__sr = FileRepositoryStudent("./test")
        except RepoError:
            assert True


    def test_filerepo_laboratory(self):
        l = Laboratory(1, 5, "abc", "dec")
        self.__lr.addItem(l)
        self.assertEqual(self.__lr.size(), 1)
        l = Laboratory(1, 5, "dca", "dec")
        self.__lr.updateItem(l)
        self.assertEqual(self.__lr.get_all()[0].getDescription(), "dca")
        self.__lr.removeItem(l.getId())
        self.assertEqual(self.__lr.size(), 0)
        self.__lr.addItem(l)
        try:
            self.__lr.LoadFromFile()
        except RepoError:
            assert True
        try:
            self.__lr = FileRepositoryLaboratory("./test")
        except RepoError:
            assert True

    def test_filerepo_studentlaboratory(self):
        sl = StudentLaboratory(1, 5, 10,5, "5")
        self.__slr.addItem(sl)
        self.assertEqual(self.__slr.size(), 1)
        sl = StudentLaboratory(1, 5, 10,5, "10")
        self.__slr.updateItem(sl)
        self.assertEqual(self.__slr.get_all()[0].getGrade(), "10")
        self.__slr.removeItem(sl.getId())
        self.assertEqual(self.__slr.size(), 0)
        self.__slr.addItem(sl)
        try:
            self.__slr.LoadFromFile()
        except RepoError:
            assert True
        try:
            self.__slr = FileRepositoryStudentLaboratory("./test")
        except RepoError:
            assert True


def Suite():
    suite = unittest.TestSuite()
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(FileRepositoryTestCase))
    return suite