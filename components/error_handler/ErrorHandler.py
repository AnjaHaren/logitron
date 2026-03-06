class CustomException(Exception):
    pass
def ExceptError(err = "Error occured"):
    raise CustomException(err)