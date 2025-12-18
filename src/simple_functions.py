
def addition(a,b):
    """
    This function will add a and b

    Args:
    a , number like object
    b , number like object
    """
    return a+b


def division(a,b):
    """
    This funtion will divide a/b and catches division by zero
    it will return False if b is 0
    """
    if b == 0:
        return False
    return a/b

