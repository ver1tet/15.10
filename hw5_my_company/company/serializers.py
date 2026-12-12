from rest_framework import serializers

from .models import Department, Employee, NewsArticle, Office, Service, Vacancy


class DepartmentSerializer(serializers.ModelSerializer):
    employees_count = serializers.IntegerField(source="employees.count", read_only=True)

    class Meta:
        model = Department
        fields = ["id", "name", "slug", "head_name", "team_size", "employees_count", "focus"]


class EmployeeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source="department.name", read_only=True, default=None)

    class Meta:
        model = Employee
        fields = [
            "id",
            "full_name",
            "role",
            "department",
            "department_name",
            "experience_years",
            "bio",
        ]


class NewsArticleSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source="get_category_display", read_only=True)

    class Meta:
        model = NewsArticle
        fields = [
            "id",
            "title",
            "category",
            "category_display",
            "summary",
            "published_at",
            "is_featured",
        ]


class OfficeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Office
        fields = ["id", "city", "address", "phone", "email", "working_hours"]


class VacancySerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacancy
        fields = ["id", "title", "location", "tech_stack", "salary_usd", "is_open"]


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            "id",
            "sku",
            "title",
            "category",
            "price_usd",
            "delivery_days",
            "description",
            "photo",
        ]
