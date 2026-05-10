from django.urls import path
from faq import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path("filtergroup/", views.FilterGroupList.as_view()),
    path("filtergroup/<int:pk>/", views.FilterGroupDetail.as_view()),
    path("subfilter/", views.SubFilterList.as_view()),
    path("subfilter/<int:pk>/", views.SubFilterDetail.as_view()),
    path("updateorder/", views.UpdateOrder.as_view()),
    path("questionsanswers/", views.QuestionsAnswersList.as_view()),
    path("questionsanswers/<int:pk>/", views.QuestionsAnswersDetail.as_view()),
    path('stats/<int:days>/', views.QuestionClickStatistikView.as_view()),
]
