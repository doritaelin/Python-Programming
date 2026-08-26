try:
    a = 10 / 0
except (ZeroDivisionError, ValueError):
    print("Exception Handled")