from django import forms
from django.db.models import Q
from .models import FoodLog, ExerciseLog, WeightEntry, FoodItem

class FoodItemForm(forms.ModelForm):
    """Form to add a new custom food item."""
    class Meta:
        model = FoodItem
        fields = ['name', 'calories']

class FoodLogForm(forms.ModelForm):
    class Meta:
        model = FoodLog
        fields = ['food_item', 'quantity']

    # This magic filters the dropdown menu
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None) # Get the user passed from the view
        super().__init__(*args, **kwargs)
        if user:
            self.fields['food_item'].queryset = FoodItem.objects.filter(
                Q(created_by=None) | Q(created_by=user)
            )
        self.fields['food_item'].empty_label = "Select Food"

class ExerciseLogForm(forms.ModelForm):
    class Meta:
        model = ExerciseLog
        fields = ['name', 'duration', 'calories_burned']

class WeightEntryForm(forms.ModelForm):
    class Meta:
        model = WeightEntry
        fields = ['weight']