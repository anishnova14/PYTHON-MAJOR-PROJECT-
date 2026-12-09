class Person:
    """Base class for people in the hospital."""

    def __init__(self, name, age, contact):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Name cannot be empty.")

        if not isinstance(age, int) or age < 0 or age > 120:
            raise ValueError("Age must be between 0 and 120.")

        if not isinstance(contact, str) or len(contact) != 10 or not contact.isdigit():
            raise ValueError("Contact must contain exactly 10 digits.")

        self.name = name.strip()
        self._age = age
        self.__contact = contact

    def show_details(self):
        """Print basic details without showing private contact information."""
        print("Name:", self.name)
        print("Age:", self._age)


class Patient(Person):
    """A patient with a diagnosis and diagnosis change history."""

    def __init__(self, name, age, contact, patient_id, diagnosis, admission_date):
        super().__init__(name, age, contact)

        if not isinstance(patient_id, str) or patient_id.strip() == "":
            raise ValueError("Patient ID cannot be empty.")

        if not isinstance(diagnosis, str) or diagnosis.strip() == "":
            raise ValueError("Diagnosis cannot be empty.")

        if not isinstance(admission_date, str) or admission_date.strip() == "":
            raise ValueError("Admission date cannot be empty.")

        self.patient_id = patient_id.strip()
        self.__diagnosis = diagnosis.strip()
        self.admission_date = admission_date.strip()
        self.__history = []

    def show_diagnosis(self):
        """Print the current diagnosis."""
        print("Diagnosis:", self.__diagnosis)

    def change_diagnosis(self, new_diagnosis, doctor_name, change_date):
        """Change the diagnosis and record who changed it and when."""
        if not isinstance(new_diagnosis, str) or new_diagnosis.strip() == "":
            raise ValueError("New diagnosis cannot be empty.")

        if not isinstance(doctor_name, str) or doctor_name.strip() == "":
            raise ValueError("Doctor name cannot be empty.")

        if not isinstance(change_date, str) or change_date.strip() == "":
            raise ValueError("Change date cannot be empty.")

        old_diagnosis = self.__diagnosis
        self.__diagnosis = new_diagnosis.strip()

        record = (
            change_date.strip() + ": "
            + doctor_name.strip() + " changed "
            + old_diagnosis + " to "
            + self.__diagnosis
        )
        self.__history.append(record)

    def show_history(self):
        """Print the diagnosis change history."""
        print("Diagnosis change history:")

        if len(self.__history) == 0:
            print("No changes yet.")
        else:
            for record in self.__history:
                print(record)


class Doctor(Person):
    """A doctor who can care for up to five patients."""

    def __init__(self, name, age, contact, specialization):
        super().__init__(name, age, contact)

        if not isinstance(specialization, str) or specialization.strip() == "":
            raise ValueError("Specialization cannot be empty.")

        self.specialization = specialization.strip()
        self.patients = []

    def assign_patient(self, patient):
        """Assign a patient unless the doctor already has five."""
        if not isinstance(patient, Patient):
            raise TypeError("Only Patient objects can be assigned.")

        if patient in self.patients:
            raise ValueError("This patient is already assigned.")

        if len(self.patients) >= 5:
            raise ValueError("A doctor can have a maximum of 5 patients.")

        self.patients.append(patient)
        print(patient.name, "was assigned to Dr.", self.name)


class Nurse(Person):
    """A nurse assigned to a ward."""

    def __init__(self, name, age, contact, ward):
        super().__init__(name, age, contact)

        if not isinstance(ward, str) or ward.strip() == "":
            raise ValueError("Ward cannot be empty.")

        self.ward = ward.strip()


# TYPICAL TEST
print("TYPICAL TEST")
patient1 = Patient(
    "Asha", 35, "9876543210",
    "P101", "Flu", "09-12-2026"
)
doctor1 = Doctor("Anish", 45, "9123456780", "General Medicine")
nurse1 = Nurse("nikhil", 30, "9988776655", "Ward A")

doctor1.assign_patient(patient1)
patient1.change_diagnosis("Viral infection", doctor1.name, "09-12-2026")

patient1.show_details()
patient1.show_diagnosis()
patient1.show_history()
print("Nurse ward:", nurse1.ward)


# BOUNDARY TEST: age 120 is allowed
print("BOUNDARY TEST")
boundary_person = Person("Boundary Person", 120, "1234567890")
boundary_person.show_details()
print("Boundary age was accepted.")


# INVALID TESTS
print("INVALID TESTS")

try:
    invalid_person = Person("Test", 121, "1234567890")
except ValueError as error:
    print("Invalid age rejected:", error)

try:
    invalid_person = Person("Test", 25, "12345")
except ValueError as error:
    print("Invalid contact rejected:", error)

try:
    invalid_patient = Patient(
        "Test Patient", 25, "1234567890",
        "", "Flu", "09-12-2026"
    )
except ValueError as error:
    print("Invalid patient ID rejected:", error)


# DOCTOR CAPACITY TEST
print("\nDOCTOR CAPACITY TEST")
busy_doctor = Doctor("Arun", 50, "9988776655", "Cardiology")

for number in range(1, 7):
    new_patient = Patient(
        "Patient " + str(number),
        30,
        str(number).zfill(10),
        "P" + str(number),
        "Check-up",
        "09-12-2026"
    )

    try:
        busy_doctor.assign_patient(new_patient)
    except ValueError as error:
        print("Patient", number, "rejected:", error)