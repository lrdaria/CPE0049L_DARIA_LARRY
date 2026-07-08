from src.auth_service.auth_service import AuthService
from src.course_service.course_service import CourseService
from src.enrollment_service.enrollment_service import EnrollmentService


class ServiceFactory:
    """
    Factory Pattern for dynamic service discovery.
    """

    @staticmethod
    def create_service(service_name: str):
        services = {
            "auth": AuthService,
            "course": CourseService,
            "enrollment": EnrollmentService
        }

        service = services.get(service_name.lower())

        if service is None:
            raise ValueError(f"Unknown service: {service_name}")

        return service()