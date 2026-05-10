from datetime import timedelta
from django.utils import timezone
from rest_framework import generics
from faq.models import FilterGroup, SubFilter, QuestionsAnswers, questionClickStatistik
from faq.serializers import (
    FilterGroupSerializer,
    SubFilterSerializer,
    QuestionsAnswersSerializer,
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Count, F
from django.core.paginator import Paginator


class FilterGroupList(generics.ListCreateAPIView):
    """List all FilterGroups, or create a new FilterGroup."""

    queryset = FilterGroup.objects.all()
    serializer_class = FilterGroupSerializer


class FilterGroupDetail(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a FilterGroup."""

    queryset = FilterGroup.objects.all()
    serializer_class = FilterGroupSerializer


class SubFilterList(generics.ListCreateAPIView):
    """List all SubFilters, or create a new SubFilter."""

    queryset = SubFilter.objects.all()
    serializer_class = SubFilterSerializer


class SubFilterDetail(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a SubFilter."""

    queryset = SubFilter.objects.all()
    serializer_class = SubFilterSerializer


from django.core.paginator import Paginator


class QuestionClickStatistikView(APIView):
    def get(self, request, days, format=None):
        days_ago = timezone.now() - timedelta(days=int(days))
        stats = (
            questionClickStatistik.objects.filter(date__gte=days_ago)
            .annotate(question_name=F("question__question"))
            .values("question_name")
            .annotate(count=Count("id"))
            .order_by(
                "-count"
            )  # Sortieren Sie die Ergebnisse in absteigender Reihenfolge nach der Anzahl der IDs
        )

        # Get limit and offset from query parameters
        limit = request.query_params.get("limit", 10)  # Default limit is 10
        offset = request.query_params.get("offset", 0)  # Default offset is 0

        # Convert offset to page number
        page_number = int(offset) // int(limit) + 1

        # Use Django's Paginator
        paginator = Paginator(stats, limit)
        page = paginator.get_page(page_number)

        # Get total count
        total_count = stats.count()

        return Response({"count": total_count, "results": page.object_list})


class UpdateOrder(APIView):
    """
    Update the order of FilterGroup and SubFilter objects.
    """

    def post(self, request, format=None):
        data = request.data

        if not isinstance(data, list):
            return Response(
                {"error": "Request data should be a list of objects."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        for item in data:
            try:
                id = item.get("id")
                order = item.get("order")
                filter_group_id = item.get("filter_group_id")

                if filter_group_id is not None:
                    # This is a SubFilter object
                    obj = SubFilter.objects.get(id=id)
                    obj.order = order
                    obj.filter_group_id = filter_group_id
                else:
                    # This is a FilterGroup object
                    obj = FilterGroup.objects.get(id=id)
                    obj.order = order

                obj.save()

            except ObjectDoesNotExist:
                return Response(
                    {"error": f"Object with id {id} does not exist."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        return Response(
            {"message": "Order updated successfully."}, status=status.HTTP_200_OK
        )


class QuestionsAnswersList(generics.ListCreateAPIView):
    """List all QuestionsAnswers, or create a new QuestionsAnswers."""

    queryset = QuestionsAnswers.objects.all()
    serializer_class = QuestionsAnswersSerializer


class QuestionsAnswersDetail(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a QuestionsAnswers."""

    queryset = QuestionsAnswers.objects.all()
    serializer_class = QuestionsAnswersSerializer
