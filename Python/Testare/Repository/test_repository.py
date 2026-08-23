from src.Repository.repository import *
from src.Domain.entities import Student
import unittest

class TestRepository(unittest.TestCase):
    def setUp(self):
        self.__repo = Repo()

    def test_repo(self):
        assert self.__repo.size() == 0
        assert len(self.__repo.get_all()) == 0
        s = Student(1, "John", 5)
        self.__repo.add_item(s)
        try:
            self.__repo.add_item(s)
            assert False
        except RepoError as re:
            assert str(re) == "Id deja existent!\n"
        try:
            self.__repo.remove_item(10)
            assert False
        except RepoError as re:
            assert str(re) == "Id inexistent!\n"
        assert self.__repo.size() == 1
        s.setName("Andrei")
        s.setGroup(10)
        self.__repo.update_item(s)
        try:
            item = self.__repo.find_by_id(20)
            assert False
        except RepoError as re:
            assert str(re) == "Id inexistent!\n"
        s = self.__repo.find_by_id(1)
        assert self.__repo.search_item(1) == True
        assert s.getName() == "Andrei"
        assert s.getGroup() == 10
        self.__repo.remove_item(s.getId())
        assert self.__repo.size() == 0

def Suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestRepository))
    return suite