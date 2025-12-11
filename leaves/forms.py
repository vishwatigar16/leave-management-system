from django import forms
from .models import Leave

class LeaveApplyForm(forms.ModelForm):
    class Meta:
        model = Leave
        fields = ['leave_type', 'start_date', 'end_date', 'reason']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'reason': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class ManagerDecisionForm(forms.ModelForm):
    decision = forms.ChoiceField(choices=[
        ('APPROVED', 'Approve'),
        ('REJECTED', 'Reject')
    ])


    class Meta:
        model = Leave
        fields = ['manager_comment']
        widgets = {
            'manager_comment': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
