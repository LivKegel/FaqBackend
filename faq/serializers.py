"""Serializers for the time_tracking app."""
from rest_framework import serializers
from faq.models import FilterGroup, SubFilter, QuestionsAnswers


class SubFilterSerializer(serializers.ModelSerializer):
    """Serializer for the SubFilter model."""

    class Meta:
        model = SubFilter
        fields = ["id", "name", "create_date", "live", "order", "filter_group"]

class FilterGroupSerializer(serializers.ModelSerializer):
    """Serializer for the FilterGroup model."""
    subfilters = SubFilterSerializer(many=True, read_only=True, source='subfilter_set')

    class Meta:
        model = FilterGroup
        fields = ["id", "name", "create_date", "live", "order", "subfilters"]


class QuestionsAnswersSerializer(serializers.ModelSerializer):
    """Serializer for the QuestionsAnswers model."""

    class Meta:
        model = QuestionsAnswers
        fields = ["id", "question", "answer", "is_approved",
                "approved_request", "tags", "created_at",
                "created_by", "updated_at", "updated_by",
                "quick_note", "long_note", "live", "live_valid_until",
                "status", "status_valid_until", "contact_mail", "email_has_sent", "filters"]


class questionClickStatistikSerializer(serializers.Serializer):
    """Serializer for the questionClickStatistik model."""
    question = serializers.CharField()
    date = serializers.DateField()
    time = serializers.TimeField()
    open_all = serializers.IntegerField()
    open_all_ids = serializers.CharField()
    session_id = serializers.CharField()
