# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:22/12/2026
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
```
html
<html>
    <head>
        <title>Forms</title>
    </head>
    <body>
        <h1 align="center">Calculate Churn Rate</h1>
        <h3 align="center">Yogesh Bala Guru.M-(26018320)</h3>
        <form method="post">
            {% csrf_token %}
            <label>Initial customer:</label>
            <input type="text" name="a" value="{{v}}"><br><br>
            <label>Present customer:</label>
            <input type="text" name="b" value="{{s}}"><br><br>
            <input type="submit" value="Calculate"><br><br>
            <label>Churn rate:</label>
            <input type="text" value="{{ChurnRate}}">
        </form>
    </body>
</html>
views.py
from django.shortcuts import render
def churn_cal(request):
    v = float(request.POST.get('a', '0'))
    s = float(request.POST.get('b', '0'))
    ChurnRate = ((v-s)/v)*100 if request.method == 'POST' else 0
    print("Initial customer =",v)
    print("Present customer =",s)
    print("ChurnRate =",ChurnRate)
    return render(request, 'yooapp/math.html',{'v': v, 's': s, 'ChurnRate': ChurnRate})
url.py
from django.contrib import admin
from django.urls import path
from yooapp import views

urlpatterns = [path('', views.churn_cal, name='churn_cal'),]
```


## OUTPUT
webpage:
![alt text](image.png)
web server:
![alt text](<Screenshot (28).png>)

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


