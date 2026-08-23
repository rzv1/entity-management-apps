import unittest

from Testare.Domain import test_validators
from Testare.Domain import test_entities
from Testare.Repository import test_repository, test_filerepository
from Testare.Controller import test_controllers

all_suites = unittest.TestSuite([test_validators.Suite(), test_entities.Suite(), test_repository.Suite(), test_controllers.Suite(), test_filerepository.Suite() ])

unittest.TextTestRunner(verbosity=2).run(all_suites)