from datetime import date


class SampleCollege:
    college_name = "SampleCollege"

    def __init__(self, student, age):
        self.student = student
        self.age = age

    def students_details(self):
        print(f"Student Name: {self.student} , Student Age: {self.age} , college Name : {self.college_name}")

    @staticmethod
    def calculate_age(birth_date):
            today = date.today()
            age = today.year - birth_date.year
            return age

    def __str__(self):
        return f"{self.student} of age {self.age}"

def calculate_age(birth_date):
        today = date.today()
        age = today.year - birth_date.year
        return age

if __name__ == '__main__':
    student2 = SampleCollege(student="Binesh", age=25)
    student1 = SampleCollege(student="BEn", age=27)
    y= calculate_age(date(1990,1,1))
    z= SampleCollege.calculate_age(date(1991, 2,2))

    print(y, z)
    print(student1)
    print(student2)
