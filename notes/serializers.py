from rest_framework import serializers
from.models import Note


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ['id', 'title', 'content', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_title(self, value):
        value = value.strip()
        if value == "":
            raise serializers.ValidationError("عنوان نمی‌تواند خالی باشد")
        if len(value) < 3:
            raise serializers.ValidationError("عنوان حداقل باید 3 کاراکتر داشته باشد")
        return value
