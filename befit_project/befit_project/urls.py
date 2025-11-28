from django.contrib import admin
from django.urls import path, include
from core.views import catalog
from core.views import catalog, plan_list, plan_create
from core.views import catalog, plan_list, plan_create, exercise_create
from core.views import catalog, plan_list, plan_create, exercise_create, statistics # <--- Dopisz statistics
from core.views import catalog, plan_list, plan_create, exercise_create, statistics, plan_detail # <--- Dopisz plan_detail
from core.views import exercise_delete # <--- Dopisz do importów
from core.views import exercise_edit # <--- Dopisz do importów

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', catalog, name='catalog'),
    path('plans/', plan_list, name='plan_list'),
    path('plans/create/', plan_create, name='plan_create'),
    path('plans/<int:plan_id>/add/', exercise_create, name='exercise_create'),
    path('statistics/', statistics, name='statistics'),
    path('plans/<int:plan_id>/', plan_detail, name='plan_detail'), # <--- NOWA ŚCIEŻKA
    path('exercises/<int:exercise_id>/delete/', exercise_delete, name='exercise_delete'),
    path('exercises/<int:exercise_id>/edit/', exercise_edit, name='exercise_edit'),
]
