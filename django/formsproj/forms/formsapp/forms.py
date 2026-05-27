from django import forms

class EmployeeForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    empid = forms.IntegerField()
    phone = forms.IntegerField()
    Desg = forms.CharField(max_length=100)
    salary = forms.IntegerField()
    exp = forms.IntegerField()

    def clean_name(self):
        name = self.cleaned_data['name']
        if ord(name[0]) >= 48 and ord(name[0]) <= 57:
            raise forms.ValidationError("name should not startswith num..!!!")
        return name
    
    def clean_age(self):
        age = self.cleaned_data['age']
        if age > 18 and age > 55:
            raise forms.ValidationError("age should not be below 18 and above 55!!!")
        return age
    
    def clean_phone_num(self):
        phone = str(self.cleaned_data['phone'])
        if len(phone) != 10:
            raise forms.ValidationError("phone no should be 10 digits only!!!")
        return phone