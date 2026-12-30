from errors.api_exc import APIException


class AuthExc(APIException):
    app = "AUTH"
