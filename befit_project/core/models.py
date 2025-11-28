from django.db import models
from django.contrib.auth.models import User

# 1. Typ Ćwiczenia
class ExerciseType(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nazwa ćwiczenia")
    description = models.TextField(blank=True, verbose_name="Opis")

    def __str__(self):
        return self.name

# 2. Plan Treningowy
class TrainingPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, verbose_name="Nazwa planu")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utworzenia")

    def __str__(self):
        return f"{self.name} ({self.user.username})"

# 3. Ćwiczenie
class Exercise(models.Model):
    plan = models.ForeignKey(TrainingPlan, on_delete=models.CASCADE)
    exercise_type = models.ForeignKey(ExerciseType, on_delete=models.CASCADE)
    repetitions = models.IntegerField(verbose_name="Liczba powtórzeń")
    sets = models.IntegerField(verbose_name="Liczba serii")

    def __str__(self):
        return f"{self.exercise_type.name} - {self.repetitions} powt."