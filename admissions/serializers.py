from rest_framework import serializers
from .models import Department, AdmissionApplication


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


class AdmissionApplicationSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.firstname', read_only=True)
    reviewer_name = serializers.CharField(source='reviewed_by.firstname', read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = AdmissionApplication
        fields = [
            'id', 'student', 'student_name', 'department_name', 'statement_of_purpose',
            'previous_education', 'status', 'reviewed_by', 'reviewer_name',
            'remarks', 'applied_date'
        ]
        read_only_fields = ['student', 'reviewed_by', 'applied_date']


