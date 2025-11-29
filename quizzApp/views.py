from django.shortcuts import render,HttpResponse

# Create your views here.
from django.db import transaction
from django.utils import timezone
from .models import Quiz, Event, UserSubmission, UserAnswer, Answer
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

# def home (request):
#     return HttpResponse("hello")

def home_view(request):
    # renders the main home page.
    return render(request, 'index.html')

# --- Quiz Views ---

def quiz_list_view(request):

    # Lists all available quizzes. (Feature: List all available quizzes [cite: 17])

    quizzes = Quiz.objects.all()
    context = {
        'quizzes': quizzes,
        'page_title': 'Available Quizzes'
    }
    return render(request, 'quiz_list.html', context)


def quiz_attempt_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    if request.method == 'POST':
        user_name = request.POST.get('user_name', 'Anonymous User') 
        score = 0
        total_questions = questions.count()
        with transaction.atomic():
            submission = UserSubmission.objects.create(
                quiz=quiz,
                user_name=user_name,
                score=0, 
            )
            for question in questions:
                selected_answer_id = request.POST.get(f'q_{question.id}')
                if selected_answer_id:
                    selected_answer = get_object_or_404(Answer, id=selected_answer_id)
                    is_correct = selected_answer.is_correct
                    UserAnswer.objects.create(
                        submission=submission,
                        question=question,
                        answer=selected_answer,
                        is_correct=is_correct
                    )
                    
                    #  Update the score
                    if is_correct:
                        score += 1
            # Update the submission with the final score
            submission.score = score
            submission.save()

        #  Redirect to the results page
        return redirect('quiz_result', submission_id=submission.id)
    
    # If it's a GET request, display the quiz form
    context = {
        'quiz': quiz,
        'questions': questions,
    }
    return render(request, 'quiz_attempt.html', context)


def quiz_result_view(request, submission_id):
    submission = get_object_or_404(
        UserSubmission.objects.select_related('quiz'), 
        id=submission_id
    )
    
    # Fetch all the answers the user provided for this submission
    user_answers = submission.user_answers.select_related('question', 'answer').all()
    
    # Get the total number of questions for the quiz
    total_questions = submission.quiz.questions.count()

    context = {
        'submission': submission,
        'user_answers': user_answers,
        'total_questions': total_questions,
    }
    return render(request, 'quiz_result.html', context)


# --- Event Views ---

def event_list_view(request):
    # Filter for events that haven't passed yet, ordered by date
    upcoming_events = Event.objects.filter(date__gte=timezone.now()).order_by('date')
    
    context = {
        'events': upcoming_events,
        'page_title': 'Upcoming Events'
    }
    return render(request, 'event_list.html', context)

@login_required 
def quiz_attempt_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    
    if request.method == 'POST':
        # User is the logged-in user
        user = request.user 
        score = 0
        
        #  Start transaction
        with transaction.atomic():
            # Create the overall submission record 
            submission = UserSubmission.objects.create(
                quiz=quiz,
                user=user, # Assign the logged-in user
                score=0,
            )

            # Iterate and process answers (loop remains the same)
            for question in questions:
                # ... (Answer processing logic remains the same) ...
                selected_answer_id = request.POST.get(f'q_{question.id}')
                
                if selected_answer_id:
                    selected_answer = get_object_or_404(Answer, id=selected_answer_id)
                    is_correct = selected_answer.is_correct
                    
                    UserAnswer.objects.create(
                        submission=submission,
                        question=question,
                        answer=selected_answer,
                        is_correct=is_correct
                    )
                    
                    if is_correct:
                        score += 1

            # Update the submission with the final score
            submission.score = score
            submission.save()

        # Redirect to the results page
        return redirect('quiz_result', submission_id=submission.id)
    
    # If it's a GET request, display the quiz form
    context = {
        'quiz': quiz,
        'questions': questions,
    }
    return render(request, 'quiz_attempt.html', context)

from django.contrib.auth.decorators import login_required 

@login_required
def quiz_history_view(request):
    submission_history = (
        UserSubmission.objects
        .filter(user=request.user)
        .select_related('quiz')
        .order_by('-submitted_at')
    )
    
    context = {
        'history': submission_history,
        'page_title': f'{request.user.username}\'s Quiz History'
    }
    return render(request, 'quiz_history.html', context)
