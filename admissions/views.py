from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Department, AdmissionApplication
from .serializers import DepartmentSerializer, AdmissionApplicationSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class DepartmentListView(generics.ListAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.AllowAny]


class ApplyAdmissionView(generics.CreateAPIView):
    queryset = AdmissionApplication.objects.all()
    serializer_class = AdmissionApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class ReviewApplicationView(generics.UpdateAPIView):
    queryset = AdmissionApplication.objects.all()
    serializer_class = AdmissionApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def update(self, request, *args, **kwargs):
        user = request.user
        instance = self.get_object()

        if user.role not in ['staff', 'professor', 'admin']:
            return Response(
                {"error": "You are not authorized to review applications."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(reviewed_by=user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class MyApplicationView(generics.ListAPIView):
    serializer_class = AdmissionApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return AdmissionApplication.objects.filter(student=user).order_by('-applied_date')
    