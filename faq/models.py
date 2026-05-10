from django.db import models

class AbsractFilter(models.Model):
    name = models.CharField(max_length=200)
    create_date = models.DateTimeField(auto_now_add=True)
    live = models.BooleanField(default=False)
    order = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        abstract = True

class FilterGroup(AbsractFilter):
    pass

    class Meta:
        ordering = ['order']

class SubFilter(AbsractFilter):
    filter_group = models.ForeignKey(FilterGroup, on_delete=models.CASCADE) #TODO nachfragen was bei delete passiert

    class Meta:
        ordering = ['order']

class AbstractQuestionsAnswers(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()
    is_approved = models.BooleanField(default=False)
    approved_request = models.BooleanField(default=False)
    tags = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.CharField(max_length=200, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.CharField(max_length=200, null=True, blank=True)
    quick_note = models.CharField(max_length=200, null=True, blank=True)
    long_note = models.TextField(null=True, blank=True)

    live = models.BooleanField(default=False)
    live_valid_until = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=100, null=True, blank=True)
    status_valid_until = models.DateField(null=True, blank=True)
    filters = models.ManyToManyField(SubFilter, blank=True)




    class Meta:
        abstract = True

class QuestionsAnswers(AbstractQuestionsAnswers):
    contact_mail = models.CharField(max_length=200, null=True, blank=True)
    email_has_sent = models.BooleanField(default=False)


    def __str__(self):
        return str(self.question)
    


class QuestionsAnswersHistory(AbstractQuestionsAnswers):
    question_answer = models.ForeignKey(QuestionsAnswers, on_delete= models.SET_NULL, null=True)

    def __str__(self):
        return str(self.question)
    
class questionClickStatistik(models.Model):
    question = models.ForeignKey(QuestionsAnswers, on_delete=models.CASCADE, default=None)
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    open_all = models.IntegerField(default=None)
    open_all_ids = models.CharField(max_length=200, null=True, blank=True, default=None)
    session_id = models.CharField(max_length=200, null=True, blank=True, default=None)



    def __str__(self):
        return str(self.question.question)
    
class searchStatistik(models.Model):
    search = models.CharField(max_length=200)
    search_key_words = models.CharField(max_length=200, null=True, blank=True)
    search_filter_ids = models.CharField(max_length=200, null=True, blank=True)
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    session_id = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return str(self.search)
    
class mailsConfiguration(models.Model):
    email = models.CharField(max_length=200)
    status_mail = models.BooleanField(default=False)
    aproved_mail = models.BooleanField(default=False)
    contact_mail = models.BooleanField(default=False)

    def __str__(self):
        return str(self.email)






