class UserServiceError(Exception):
    pass


class UserAlreadyExist(UserServiceError):
    pass


class UserNotFound(UserServiceError):
    pass


class UserAlreadyActive(UserServiceError):
    pass


class UserActivationTokenIsInvalid(UserServiceError):
    pass