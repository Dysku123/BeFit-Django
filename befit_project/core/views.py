from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import ExerciseType, TrainingPlan
from .models import Exercise, ExerciseType, TrainingPlan
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import render, redirect, get_object_or_404


def catalog(request):
    types = ExerciseType.objects.all()
    return render(request, 'catalog.html', {'types': types})

@login_required
def plan_list(request):
    plans = TrainingPlan.objects.filter(user=request.user)
    return render(request, 'plan_list.html', {'plans': plans})

@login_required
def plan_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        TrainingPlan.objects.create(user=request.user, name=name) 
        return redirect('plan_list')
    return render(request, 'plan_create.html')

@login_required
def exercise_create(request, plan_id):
    plan = TrainingPlan.objects.get(id=plan_id, user=request.user)
    types = ExerciseType.objects.all()
    
    if request.method == 'POST':
        type_id = request.POST.get('type_id')
        reps = request.POST.get('reps')
        sets = request.POST.get('sets')

        Exercise.objects.create(
            plan=plan,
            exercise_type_id=type_id,
            repetitions=reps,
            sets=sets
        )
        return redirect('plan_list') 
    
    return render(request, 'exercise_create.html', {'plan': plan, 'types': types})

@login_required
def statistics(request):

    start_date = timezone.now() - timedelta(days=28)

    stats = Exercise.objects.filter(
        plan__user=request.user,
        plan__created_at__gte=start_date
    ).values('exercise_type__name').annotate(total=Count('id'))

    return render(request, 'statistics.html', {'stats': stats})

@login_required
def plan_detail(request, plan_id):

    plan = get_object_or_404(TrainingPlan, id=plan_id, user=request.user)
    
    exercises = Exercise.objects.filter(plan=plan)
    
    return render(request, 'plan_detail.html', {'plan': plan, 'exercises': exercises})

@login_required
def exercise_delete(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id, plan__user=request.user)
    
    if request.method == 'POST':
        plan_id = exercise.plan.id
        exercise.delete()
        return redirect('plan_detail', plan_id=plan_id)
        
    return redirect('plan_list')

@login_required
def exercise_edit(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id, plan__user=request.user)
    types = ExerciseType.objects.all()

    if request.method == 'POST':
        exercise.exercise_type_id = request.POST.get('type_id')
        exercise.repetitions = request.POST.get('reps')
        exercise.sets = request.POST.get('sets')
        exercise.save()
        return redirect('plan_detail', plan_id=exercise.plan.id)

    return render(request, 'exercise_edit.html', {'exercise': exercise, 'types': types})