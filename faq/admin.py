from django.contrib import admin
from .models import FilterGroup, SubFilter, QuestionsAnswers

admin.site.register(FilterGroup)
admin.site.register(SubFilter)
admin.site.register(QuestionsAnswers)

# Register your models here.
