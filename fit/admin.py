from django.contrib import admin
from .models import FoodItem, FoodLog, ExerciseLog, WeightEntry

# Register your models here.

# 1. FoodItem: CRITICAL
# You need this registered so you can log in to /admin and add 
# the list of foods (Apple, Banana, Rice) your users will search for.
@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'calories')
    search_fields = ('name',)

# 2. User Logs (Optional but helpful for debugging)
# Registering these lets you see what your users are logging.
@admin.register(FoodLog)
class FoodLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'food_item', 'quantity', 'date')
    list_filter = ('date', 'user')

@admin.register(ExerciseLog)
class ExerciseLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'duration', 'calories_burned', 'date')
    list_filter = ('date', 'user')

@admin.register(WeightEntry)
class WeightEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'weight', 'date')
    list_filter = ('user',)