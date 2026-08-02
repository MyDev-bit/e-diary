class ServerError(Exception):
    def __init__(self) -> None:
        self.status_code = 500
        self.detail = "Внутренняя ошибка сервера"


class UserExists(ServerError):
    def __init__(self) -> None:
        self.status_code = 409
        self.detail = "Пользователь уже существует"


class NotWroteAllData(ServerError):
    def __init__(self) -> None:
        self.status_code = 400
        self.detail = "Не все обязательные данные заполнены"


class NotPermissions(ServerError):
    def __init__(self) -> None:
        self.status_code = 403
        self.detail = "Недостаточно прав для выполнения данного действия"


class NotFound(ServerError):
    def __init__(self) -> None:
        self.status_code = 404
        self.detail = "Запрашиваемые данные не найдены"


class NotInAccount(ServerError):
    def __init__(self) -> None:
        self.status_code = 401
        self.detail = "Требуется авторизация"


class InvalidCred(ServerError):
    def __init__(self) -> None:
        self.status_code = 401
        self.detail = "Неверный логин или пароль"


class InAccount(ServerError):
    def __init__(self) -> None:
        self.status_code = 409
        self.detail = "Пользователь уже авторизован"


class InCorrectCode(ServerError):
    def __init__(self) -> None:
        self.status_code = 400
        self.detail = "Неверно введён код подтверждения"


class UserInClass(ServerError):
    def __init__(self) -> None:
        self.status_code = 409
        self.detail = "Пользователь уже состоит в классе"


class ServerInMaintenance(ServerError):
    def __init__(self) -> None:
        self.status_code  = 503
        self.detail = "Сервер на тех обслуживании"

class ConnectError(Exception):
    pass
