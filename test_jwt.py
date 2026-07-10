from src.auth_service.jwt_service import JWTService

jwt_service = JWTService()

token = jwt_service.generate_token("Larry")

print("===== GENERATED TOKEN =====")
print(token)

print()

print("===== DECODED PAYLOAD =====")
print(jwt_service.verify_token(token))