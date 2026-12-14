from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from OnlineCourse.models import Course, Lesson, Question, Choice

class Command(BaseCommand):
    help = "Create demo course, lesson, questions, and choices."
    def handle(self, *args, **kwargs):
        course, _ = Course.objects.get_or_create(name="Python Programming", defaults={"description":"Learn Python fundamentals."})
        lesson, _ = Lesson.objects.get_or_create(course=course, title="Python Basics", defaults={"content":"Variables, data types, and expressions.", "order":1})
        samples = [
            ("Which keyword defines a function in Python?", [("func",False),("def",True),("function",False),("define",False)]),
            ("Which data type stores True or False?", [("str",False),("int",False),("bool",True),("list",False)]),
            ("Which symbol starts a comment in Python?", [("//",False),("#",True),("<!--",False),("**",False)]),
        ]
        for index, (question_text, choices) in enumerate(samples, 1):
            q, _ = Question.objects.get_or_create(lesson=lesson, text=question_text, defaults={"order":index})
            for choice_text, correct in choices:
                Choice.objects.get_or_create(question=q, text=choice_text, defaults={"is_correct":correct})
        if not User.objects.filter(username="student").exists():
            User.objects.create_user(username="student", password="Student123!")
        self.stdout.write(self.style.SUCCESS("Demo data ready. Admin: create a superuser. Student login: student / Student123!"))
