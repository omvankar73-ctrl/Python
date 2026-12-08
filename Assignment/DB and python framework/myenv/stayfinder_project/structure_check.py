
files = [
    "manage.py",
    "stayfinder_project/settings.py",
    "stayfinder_project/urls.py",
    "stayfinder_project/wsgi.py",
    "stayfinder_project/asgi.py",
    "stayfinder_project/models.py"
]

for file_name in files:
    try:
        with open(file_name, "r") as file:
            lines = file.readlines()
            print(file_name, ":", len(lines), "lines")

    except FileNotFoundError:
        print(file_name, ": MISSING")
