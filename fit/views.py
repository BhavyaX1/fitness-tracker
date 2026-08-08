from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, F
from django.core.serializers.json import DjangoJSONEncoder
import json
from datetime import date
from .models import FoodLog, ExerciseLog, WeightEntry, FoodItem
from .forms import FoodLogForm, ExerciseLogForm, WeightEntryForm, FoodItemForm

# --- AUTHENTICATION ---
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

# --- ADDING DATA ---

@login_required(login_url='login')
def log_food(request):
    if request.method == 'POST':
        # We pass 'user' to the form so it can filter the dropdown
        form = FoodLogForm(request.POST, user=request.user)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
    return redirect('dashboard')

@login_required(login_url='login')
def add_food_item(request):
    """Allows user to create a custom food."""
    if request.method == 'POST':
        form = FoodItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = request.user # Mark as custom!
            item.save()
    return redirect('dashboard')

@login_required(login_url='login')
def log_exercise(request):
    if request.method == 'POST':
        form = ExerciseLogForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
    return redirect('dashboard')

@login_required(login_url='login')
def log_weight(request):
    if request.method == 'POST':
        form = WeightEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
    return redirect('dashboard')

# --- DELETING DATA (Exclusive to User) ---

@login_required(login_url='login')
def delete_food_log(request, id):
    # get_object_or_404 ensures we only delete if it exists AND belongs to request.user
    log = get_object_or_404(FoodLog, id=id, user=request.user)
    log.delete()
    return redirect('dashboard')

@login_required(login_url='login')
def delete_exercise_log(request, id):
    log = get_object_or_404(ExerciseLog, id=id, user=request.user)
    log.delete()
    return redirect('dashboard')

@login_required(login_url='login')
def delete_weight_log(request, id):
    log = get_object_or_404(WeightEntry, id=id, user=request.user)
    log.delete()
    return redirect('dashboard')


@login_required(login_url='login')
def add_food_item(request):
    """Allows user to create a custom food."""
    if request.method == 'POST':
        form = FoodItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = request.user # Mark as custom!
            item.save()
    return redirect('dashboard')

# --- DASHBOARD ---

@login_required(login_url='login')
def dashboard(request):
    user = request.user
    today_date = date.today()

    todays_food = FoodLog.objects.filter(user=user, date=today_date)
    todays_exercise = ExerciseLog.objects.filter(user=user, date=today_date)

    calories_in = todays_food.aggregate(total=Sum(F('food_item__calories') * F('quantity')))['total'] or 0
    calories_out = todays_exercise.aggregate(total=Sum('calories_burned'))['total'] or 0
    net_calories = calories_in - calories_out

    # IMPORTANT: We added 'id' to these queries so the delete button knows what ID to target
    all_food_logs = list(FoodLog.objects.filter(user=user).values(
        'id', 'date', 'quantity', 'food_item__name', 'food_item__calories'
    ))
    all_exercise_logs = list(ExerciseLog.objects.filter(user=user).values(
        'id', 'date', 'name', 'duration', 'calories_burned'
    ))
    all_weight_logs = list(WeightEntry.objects.filter(user=user).order_by('date').values(
        'id', 'date', 'weight'
    ))

    context = {
        'calories_in': round(calories_in),
        'calories_out': round(calories_out),
        'net_calories': round(net_calories),
        'todays_food': todays_food,
        'todays_exercise': todays_exercise,
        
        # Forms
        'food_form': FoodLogForm(user=request.user), # Pass user here too!
        'custom_food_form': FoodItemForm(), # New form
        'exercise_form': ExerciseLogForm(),
        'weight_form': WeightEntryForm(),
        
        # JSON
        'food_history_json': json.dumps(all_food_logs, cls=DjangoJSONEncoder),
        'exercise_history_json': json.dumps(all_exercise_logs, cls=DjangoJSONEncoder),
        'weight_history_json': json.dumps(all_weight_logs, cls=DjangoJSONEncoder),
    }
    return render(request, 'fitness_tracker_dashboard.html', context)