from django import forms
from .models import Student  # assuming you have a Student model

class StudentForm(forms.ModelForm):   # ✅ correct capitalization
    class Meta:
        model = Student
        fields = '__all__'
