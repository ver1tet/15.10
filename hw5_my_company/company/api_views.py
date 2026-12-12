from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .data import COMPANY_PROFILE
from .models import Department, Employee, NewsArticle, Office, Service, Vacancy
from .serializers import (
    DepartmentSerializer,
    EmployeeSerializer,
    NewsArticleSerializer,
    OfficeSerializer,
    ServiceSerializer,
    VacancySerializer,
)


class DepartmentViewSet(viewsets.ModelViewSet):
    """REST API колекція відділів компанії (/api/v1/departments/)."""

    queryset = Department.objects.prefetch_related("employees").all().order_by("id")
    serializer_class = DepartmentSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """REST API колекція співробітників (/api/v1/employees/?department=<slug>)."""

    serializer_class = EmployeeSerializer

    def get_queryset(self):
        qs = Employee.objects.select_related("department").all().order_by("id")
        dept_slug = self.request.query_params.get("department")
        if dept_slug:
            qs = qs.filter(department__slug=dept_slug)
        return qs


class NewsArticleViewSet(viewsets.ModelViewSet):
    """REST API колекція новин (/api/v1/news/?category=releases|events|press)."""

    serializer_class = NewsArticleSerializer

    def get_queryset(self):
        qs = NewsArticle.objects.all().order_by("-published_at", "-id")
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category=category)
        return qs


class OfficeViewSet(viewsets.ModelViewSet):
    """REST API колекція офісів компанії (/api/v1/offices/)."""

    queryset = Office.objects.all().order_by("id")
    serializer_class = OfficeSerializer


class VacancyViewSet(viewsets.ModelViewSet):
    """REST API колекція вакансій (/api/v1/vacancies/?is_open=true|false)."""

    serializer_class = VacancySerializer

    def get_queryset(self):
        qs = Vacancy.objects.all().order_by("id")
        is_open = self.request.query_params.get("is_open")
        if is_open in ("true", "1"):
            qs = qs.filter(is_open=True)
        elif is_open in ("false", "0"):
            qs = qs.filter(is_open=False)
        return qs


class ServiceViewSet(viewsets.ModelViewSet):
    """REST API колекція послуг із пагінацією по 25 на сторінку (/api/v1/services/)."""

    serializer_class = ServiceSerializer

    def get_queryset(self):
        qs = Service.objects.all().order_by("id")
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category__icontains=category)
        return qs


class CompanyOverviewAPIView(APIView):
    """Зведений JSON-ендпоінт компанії та всіх колекцій БД (/api/v1/overview/)."""

    def get(self, request):
        departments = Department.objects.prefetch_related("employees").all().order_by("id")
        employees = Employee.objects.select_related("department").all().order_by("id")
        news = NewsArticle.objects.all().order_by("-published_at", "-id")
        offices = Office.objects.all().order_by("id")
        vacancies = Vacancy.objects.all().order_by("id")
        services_count = Service.objects.count()

        return Response(
            {
                "company": COMPANY_PROFILE["name"],
                "hq": COMPANY_PROFILE["hq"],
                "counts": {
                    "departments": departments.count(),
                    "employees": employees.count(),
                    "news": news.count(),
                    "offices": offices.count(),
                    "vacancies": vacancies.count(),
                    "services": services_count,
                },
                "departments": DepartmentSerializer(departments, many=True).data,
                "employees": EmployeeSerializer(employees, many=True).data,
                "news": NewsArticleSerializer(news, many=True).data,
                "offices": OfficeSerializer(offices, many=True).data,
                "vacancies": VacancySerializer(vacancies, many=True).data,
            },
            status=status.HTTP_200_OK,
        )
