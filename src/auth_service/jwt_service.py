import datetime
import jwt


class JWTService:

    SECRET_KEY = "SoftwareDesignFinalExamSecret"

    def generate_token(self, username):

        payload = {
            "username": username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        }

        return jwt.encode(
            payload,
            self.SECRET_KEY,
            algorithm="HS256"
        )

    def verify_token(self, token):

        try:
            decoded = jwt.decode(
                token,
                self.SECRET_KEY,
                algorithms=["HS256"]
            )
            return decoded

        except jwt.ExpiredSignatureError:
            return "Token Expired"

        except jwt.InvalidTokenError:
            return "Invalid Token"