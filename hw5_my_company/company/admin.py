from django.contrib import admin
from django.utils.html import format_html

from .models import Department, Employee, NewsArticle, Office, Service, Vacancy

admin.site.site_header = "NovaSphere Tech — Панель адміністратора"
admin.site.site_title = "NovaSphere Admin"
admin.site.index_title = "Керування даними компанії"


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "head_name", "team_size")
    search_fields = ("name", "head_name")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "role", "department", "experience_years")
    list_filter = ("department",)
    search_fields = ("full_name", "role")


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "published_at", "is_featured")
    list_filter = ("category", "is_featured")
    search_fields = ("title", "summary")


@admin.register(Office)
class OfficeAdmin(admin.ModelAdmin):
    list_display = ("id", "city", "address", "phone", "email")
    search_fields = ("city", "address")


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "location", "salary_usd", "is_open")
    list_filter = ("is_open",)
    search_fields = ("title", "tech_stack")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "photo_preview", "sku", "title", "category", "price_usd", "delivery_days")
    list_filter = ("category",)
    search_fields = ("sku", "title", "description")
    readonly_fields = ("photo_preview",)
    fields = ("sku", "title", "category", "price_usd", "delivery_days", "description", "photo", "photo_preview")

    @admin.display(description="Фото")
    def photo_preview(self, obj: Service) -> str:
        if obj.photo:
            return format_html(
                '<img src="{}" alt="{}" style="height:48px;width:72px;object-fit:cover;border-radius:6px;border:1px solid #cbd5e1;" />',
                obj.photo.url,
                obj.title,
            )
        return "—"
