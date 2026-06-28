import datetime


def get_time():
    return datetime.datetime.now().isoformat()


def echo(text: str):
    return text


def add(a: int, b: int):
    return a + b
