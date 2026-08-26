from Controller.controllers import StudentController, LaboratoryController, StudentLaboratoryController
from Domain.validators import StudentValidator, LaboratoryValidator, StudentLaboratoryValidator
from Repository.file_repository import FileRepositoryStudent, FileRepositoryLaboratory, FileRepositoryStudentLaboratory
from UI.console import Console

studentRepo = FileRepositoryStudent("files/students.csv")
laboratoryRepo = FileRepositoryLaboratory("files/laboratory.txt")
studentlaboratoryRepo = FileRepositoryStudentLaboratory("files/studentlaboratory.txt")

studentValidator = StudentValidator()
laboratoryValidator = LaboratoryValidator()
studentlaboratoryValidator = StudentLaboratoryValidator(studentRepo, laboratoryRepo)

studentController = StudentController(studentValidator, studentRepo)
laboratoryController = LaboratoryController(laboratoryValidator, laboratoryRepo)
studentlaboratoryController = StudentLaboratoryController(studentlaboratoryValidator, studentRepo, laboratoryRepo, studentlaboratoryRepo)

ui = Console(studentController, laboratoryController, studentlaboratoryController)

ui.run()