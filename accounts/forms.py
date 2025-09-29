from allauth.account.forms import SignupForm
from django import forms

class CustomSignupForm(SignupForm):
    first_name = forms.CharField(
        max_length=30,
        label='First Name',
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your first name',
            'style': 'width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px;'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        label='Last Name',
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your last name',
            'style': 'width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px;'
        })
    )
    
    def save(self, request):
        # Call the parent class's save method
        user = super().save(request)
        
        # Add the custom field data
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.save()
        
        return user