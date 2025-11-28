from django.contrib import admin
from .models import ExerciseType, TrainingPlan, Exercise

admin.site.register(ExerciseType)
admin.site.register(TrainingPlan)
admin.site.register(Exercise)