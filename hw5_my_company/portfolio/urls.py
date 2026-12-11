from django.urls import path

from . import views

urlpatterns = [
    path("projects/", views.ProjectListView.as_view(), name="projects"),
    path("projects/cloud/", views.CloudProjectsView.as_view(), name="projects-cloud"),
    path("projects/fintech/", views.FintechProjectsView.as_view(), name="projects-fintech"),
    path("projects/ai/", views.AiProjectsView.as_view(), name="projects-ai"),
    path("projects/<path:_>/", views.ProjectListView.as_view(), name="projects-catchall"),
]
