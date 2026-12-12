import json

from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .data import COMPANY_PROFILE
from .models import Department, Employee, NewsArticle, Office, Vacancy


def _serialize_vacancy(v: Vacancy) -> dict:
    return {
        "id": v.id,
        "title": v.title,
        "location": v.location,
        "tech_stack": v.tech_stack,
        "salary_usd": v.salary_usd,
        "is_open": v.is_open,
    }


@require_http_methods(["GET"])
def api_overview(request: HttpRequest) -> JsonResponse:
    """Повертає зведені дані компанії та всі 5 таблиць БД у форматі JSON."""
    departments = [
        {
            "id": d.id,
            "name": d.name,
            "slug": d.slug,
            "head_name": d.head_name,
            "team_size": d.team_size,
            "focus": d.focus,
        }
        for d in Department.objects.all().order_by("id")
    ]
    employees = [
        {
            "id": e.id,
            "full_name": e.full_name,
            "role": e.role,
            "department": e.department.name if e.department else None,
            "experience_years": e.experience_years,
            "bio": e.bio,
        }
        for e in Employee.objects.select_related("department").all().order_by("id")
    ]
    news = [
        {
            "id": n.id,
            "title": n.title,
            "category": n.get_category_display(),
            "summary": n.summary,
            "published_at": n.published_at.isoformat(),
            "is_featured": n.is_featured,
        }
        for n in NewsArticle.objects.all().order_by("-published_at", "-id")
    ]
    offices = [
        {
            "id": o.id,
            "city": o.city,
            "address": o.address,
            "phone": o.phone,
            "email": o.email,
            "working_hours": o.working_hours,
        }
        for o in Office.objects.all().order_by("id")
    ]
    vacancies = [_serialize_vacancy(v) for v in Vacancy.objects.all().order_by("id")]

    return JsonResponse(
        {
            "company": COMPANY_PROFILE["name"],
            "hq": COMPANY_PROFILE["hq"],
            "counts": {
                "departments": len(departments),
                "employees": len(employees),
                "news": len(news),
                "offices": len(offices),
                "vacancies": len(vacancies),
            },
            "departments": departments,
            "employees": employees,
            "news": news,
            "offices": offices,
            "vacancies": vacancies,
        }
    )


@csrf_exempt
@require_http_methods(["GET", "POST"])
def api_vacancies(request: HttpRequest) -> JsonResponse:
    """GET: список вакансій; POST: створення нової вакансії з React-клієнта."""
    if request.method == "GET":
        items = [_serialize_vacancy(v) for v in Vacancy.objects.all().order_by("id")]
        return JsonResponse({"vacancies": items})

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"error": "Некоректний JSON у тілі запиту."}, status=400)

    title = str(payload.get("title", "")).strip()
    location = str(payload.get("location", "")).strip()
    tech_stack = str(payload.get("tech_stack", "")).strip()
    salary_raw = payload.get("salary_usd")

    if not (title and location and tech_stack):
        return JsonResponse(
            {"error": "Поля title, location та tech_stack є обов'язковими."},
            status=400,
        )

    salary_usd = int(salary_raw) if salary_raw not in (None, "") else None
    vacancy = Vacancy.objects.create(
        title=title,
        location=location,
        tech_stack=tech_stack,
        salary_usd=salary_usd,
        is_open=bool(payload.get("is_open", True)),
    )
    return JsonResponse(_serialize_vacancy(vacancy), status=201)


@csrf_exempt
@require_http_methods(["DELETE"])
def api_vacancy_detail(request: HttpRequest, pk: int) -> JsonResponse:
    """DELETE: видалення вакансії за ID."""
    deleted, _ = Vacancy.objects.filter(id=pk).delete()
    if not deleted:
        return JsonResponse({"error": "Вакансію не знайдено."}, status=404)
    return JsonResponse({"deleted": pk})
