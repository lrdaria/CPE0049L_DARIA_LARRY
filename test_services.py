from src.course_service.course_service import CourseService
from src.enrollment_service.enrollment_service import EnrollmentService
from src.auth_service.jwt_service import JWTService


def test_get_courses():

    service = CourseService()

    courses = service.get_courses()

    assert "CPE0049" in courses
    assert "CPE0050" in courses


def test_successful_enrollment():

    enrollment = EnrollmentService()

    course = {
        "name": "Software Design",
        "slots": 2
    }

    success, message = enrollment.enroll(course)

    assert success is True
    assert course["slots"] == 1


def test_failed_enrollment():

    enrollment = EnrollmentService()

    course = {
        "name": "Computer Architecture",
        "slots": 0
    }

    success, message = enrollment.enroll(course)

    assert success is False


def test_generate_token():

    jwt_service = JWTService()

    token = jwt_service.generate_token("Larry")

    assert token is not None


def test_verify_token():

    jwt_service = JWTService()

    token = jwt_service.generate_token("Larry")

    decoded = jwt_service.verify_token(token)

    assert decoded["username"] == "Larry"