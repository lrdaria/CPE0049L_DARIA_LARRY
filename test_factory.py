from src.shared.service_factory import ServiceFactory

print(type(ServiceFactory.create_service("auth")).__name__)
print(type(ServiceFactory.create_service("course")).__name__)
print(type(ServiceFactory.create_service("enrollment")).__name__)