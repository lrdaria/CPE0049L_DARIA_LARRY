class EnrollmentService:

    def enroll(self, course):

        if course["slots"] <= 0:
            return False, "Course is full."

        course["slots"] -= 1

        return True, "Enrollment successful."