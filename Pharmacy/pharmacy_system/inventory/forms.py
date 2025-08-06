from django import forms
from .models import Pharmacist, Employee, Medicine

class PharmacistForm(forms.ModelForm):
    class Meta:
        model = Pharmacist
        fields = ['name', 'mobile_no', 'address', 'pay']

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'mobile_no', 'address', 'pay']

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'quantity', 'price', 'mfg_date', 'exp_date']

    def clean(self):
        cleaned_data = super().clean()
        mfg_date = cleaned_data.get('mfg_date')
        exp_date = cleaned_data.get('exp_date')
        if mfg_date and exp_date and exp_date <= mfg_date:
            raise forms.ValidationError("Expiry date must be after manufacture date.")
        return cleaned_data