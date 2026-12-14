from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Course, Lesson, Question, Choice, Submission

def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, "OnlineCourse/course_details_bootstrap.html", {"course": course})

@login_required
def submit(request, lesson_id):
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    questions = list(lesson.questions.prefetch_related("choices").all())
    if request.method != "POST":
        return render(request, "OnlineCourse/mock_exam.html", {"lesson": lesson, "questions": questions})
    score = 0
    for question in questions:
        selected_id = request.POST.get(f"question_{question.id}")
        if selected_id:
            selected = question.choices.filter(pk=selected_id).first()
            if selected and selected.is_correct:
                score += 1
    submission = Submission.objects.create(
        student=request.user, lesson=lesson, score=score, total_questions=len(questions)
    )
    return redirect("show_exam_result", submission_id=submission.id)

@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id, student=request.user)
    questions = submission.lesson.questions.prefetch_related("choices").all()
    return render(request, "OnlineCourse/exam_result.html", {
        "submission": submission, "questions": questions,
    })
