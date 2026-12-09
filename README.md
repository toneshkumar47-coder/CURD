# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date: 12-10-2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
##admin.py
 ```from django.contrib import admin
from .models import Student

admin.site.register(Student)
```

##models.py
```
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20)
    email = models.EmailField()
    department = models.CharField(max_length=50)
    age = models.IntegerField()

    def __str__(self):
        return self.name
```

## OUTPUT
<img width="700" height="500" alt="ex3o1" src="https://github.com/user-attachments/assets/7e6a8f8e-22a2-4594-bff9-d81ec2cfec1f" />
<img width="700" height="500" alt="ex3o2" src="https://github.com/user-attachments/assets/d6e19e70-83db-49c2-8d1a-974e8a664149" />
## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


