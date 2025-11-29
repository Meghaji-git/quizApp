from django.db import models

# --- Quiz Models ---

class Quiz(models.Model):
    title = models.CharField(max_length=255,blank=True,null=True) 
    description = models.TextField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True,blank=True,null=True)
    updated_at = models.DateTimeField(auto_now=True,blank=True,null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Quizzes"
        ordering = ['-created_at']


class Question(models.Model):
    QUESTION_TYPES = (('MC', 'Multiple Choice'),('SA', 'Single Answer'),)
    quiz = models.ForeignKey(Quiz,on_delete=models.CASCADE,related_name='questions',blank=True,null=True)
    text = models.TextField(blank=True,null=True)
    question_type = models.CharField(max_length=2,choices=QUESTION_TYPES,default='MC',blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True,blank=True,null=True)

    def __str__(self):
        return f"Q: {self.text[:50]}... (Quiz: {self.quiz.title})"


class Answer(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE,related_name='answers',blank=True,null=True)
    text = models.CharField(max_length=255,blank=True,null=True)
    is_correct = models.BooleanField(default=False,blank=True,null=True)

    def __str__(self):
        return f"A: {self.text[:50]}... (Correct: {self.is_correct})"


# User Submission Models ---

class UserSubmission(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE,blank=True,null=True)
    user_name = models.CharField(max_length=100,blank=True,null=True) 
    score = models.IntegerField(default=0,blank=True,null=True)
    submitted_at = models.DateTimeField(auto_now_add=True,blank=True,null=True)

    def __str__(self):
        return f"Submission by {self.user_name} on {self.quiz.title} - Score: {self.score}"


class UserAnswer(models.Model):
    submission = models.ForeignKey(UserSubmission,on_delete=models.CASCADE,related_name='user_answers',blank=True,null=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE,blank=True,null=True)
    answer = models.ForeignKey(Answer,on_delete=models.CASCADE,null=True,blank=True) 
    is_correct = models.BooleanField(default=False,blank=True,null=True) 

    def __str__(self):
        return f"UserAnswer for Q: {self.question.id} in Submission: {self.submission.id}"


# --- Event Model ---

class Event(models.Model):
    title = models.CharField(max_length=255,blank=True,null=True)
    description = models.TextField(blank=True,null=True)
    date = models.DateTimeField(blank=True,null=True) # Use DateTimeField for storing date and time
    location = models.CharField(max_length=255,blank=True,null=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['date']


from django.contrib.auth.models import User

class UserSubmission(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE,blank=True,null=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE,blank=True,null=True)
    score = models.IntegerField(default=0,blank=True,null=True)
    submitted_at = models.DateTimeField(auto_now_add=True,blank=True,null=True)

    def __str__(self):
        username = self.user.username if self.user else "Anonymous"
        return f"Submission by {username} on {self.quiz.title} - Score: {self.score}"


class UserAnswer(models.Model):
    submission = models.ForeignKey(UserSubmission,on_delete=models.CASCADE,related_name='user_answers',blank=True,null=True)
    question = models.ForeignKey('Question', on_delete=models.CASCADE,blank=True,null=True)
    answer = models.ForeignKey('Answer',on_delete=models.CASCADE,null=True,blank=True) 
    is_correct = models.BooleanField(default=False,blank=True,null=True) 

    def __str__(self):
        return f"UserAnswer for Q: {self.question.id} in Submission: {self.submission.id}"
