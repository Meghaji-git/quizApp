from django.contrib import admin
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer, Event
from django.contrib.auth.models import User

# Register your models here.

# --- Quiz Models Admin Setup ---

class AnswerInline(admin.TabularInline):
    """Inline for Answers to be managed directly within the Question admin form."""
    model = Answer
    extra = 4 # Display 4 empty answer forms by default

class QuestionAdmin(admin.ModelAdmin):
    """Admin display for Question model."""
    list_display = ('text', 'quiz', 'question_type')
    list_filter = ('quiz', 'question_type')
    search_fields = ('text',)
    inlines = [AnswerInline]

class QuestionInline(admin.StackedInline):
    """Inline for Questions to be managed directly within the Quiz admin form."""
    model = Question
    show_change_link = True # Allows navigating to the Question's own change form
    extra = 1 # Display 1 empty question form by default

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    """Admin display for Quiz model."""
    list_display = ('title', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    inlines = [QuestionInline]
    # Fields displayed on the form
    fields = ('title', 'description') 


# --- Submission Models Admin Setup ---
from django.contrib import admin
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer, Event
from django.contrib.auth.models import User # Ensure User is imported if used in other admin configs

# ... (AnswerInline, QuestionAdmin, QuestionInline, QuizAdmin remain the same) ...


# --- Submission Models Admin Setup ---

class UserAnswerInline(admin.TabularInline):
    """Inline for UserAnswers to show what the user selected in a submission."""
    model = UserAnswer
    # Make fields read-only for review
    readonly_fields = ('question', 'answer', 'is_correct')
    # Prevent adding/deleting answers here
    can_delete = False
    max_num = 0

@admin.register(UserSubmission)
class UserSubmissionAdmin(admin.ModelAdmin):
    """Admin display for UserSubmission model."""
    # 🚨 CORRECTION 1: Changed 'user_name' to 'user' in list_display
    list_display = ('user', 'quiz', 'score', 'submitted_at')
    
    list_filter = ('quiz', 'submitted_at')
    search_fields = ('user__username',) # Search by the related User's username
    
    # 🚨 CORRECTION 2: Changed 'user_name' to 'user' in fields
    fields = ('quiz', 'user', 'score', 'submitted_at')
    
    # 🚨 CORRECTION 3: Changed 'user_name' to 'user' in readonly_fields
    readonly_fields = ('quiz', 'user', 'score', 'submitted_at')
    inlines = [UserAnswerInline]

# ... (EventAdmin and final registration calls remain the same) ...
# --- Event Model Admin Setup ---

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Admin display for Event model."""
    list_display = ('title', 'date', 'location')
    list_filter = ('date', 'location')
    search_fields = ('title', 'description', 'location')
    date_hierarchy = 'date' # Adds a date navigation bar

# --- Register remaining models ---
# Register Question using its custom ModelAdmin
admin.site.register(Question, QuestionAdmin)