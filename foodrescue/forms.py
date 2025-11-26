from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone', 'address', 'profile_picture']  
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 w-full'}),
            'address': forms.Textarea(attrs={'class': 'border rounded px-3 py-2 w-full', 'rows': 3}),
            'profile_picture': forms.ClearableFileInput(attrs={'class': 'border rounded px-3 py-2 w-full'})  # Styling untuk file input
        }
