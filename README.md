# OnlineCourse Django project

## Run on Windows PowerShell
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py manage.py makemigrations OnlineCourse
py manage.py migrate
py manage.py seed_demo
py manage.py createsuperuser
py manage.py runserver
```

Admin: http://127.0.0.1:8000/admin/  
Course page: http://127.0.0.1:8000/course/1/  
Student login: http://127.0.0.1:8000/accounts/login/ (username `student`, password `Student123!`)

## Required screenshots
1. Log in to `/admin/` and capture the left-side app list showing **Authentication and Authorization** and **OnlineCourse**. Save as `03-admin-site.png`.
2. Log in at `/accounts/login/` using `student` / `Student123!`. Open `/lesson/1/exam/`, submit answers, then capture the result page showing Congratulations, score, and exam results as `07-final.png`.

## GitHub URLs
Create a public GitHub repository, upload the project, then copy each file's GitHub URL using the file view's **Copy permalink** or browser address bar. Do not submit local file paths.
