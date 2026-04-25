from django import forms
from .models import ecommerce,Category, Sub_Category
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'category': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class':'form-control'}),
            'sub_category': forms.TextInput(attrs={'class':'form-control'})
        }
class Product_Form(forms.ModelForm):
    class Meta:
        model = ecommerce
        fields=['product_name','image','product_short_description','product_type','product_full_description','qr_image']
        widgets = { 'product_name': forms.TextInput(attrs={'class':'form-control'}),
                    'product_short_description': forms.TextInput(attrs={'class': 'form-control'}),
                    'product_type': forms.TextInput(attrs={'class':'form-control'}),
                    'image': forms.FileInput(attrs={'class':'form-control'}),
                    'product_full_description': forms.Textarea(attrs={'class':'form-control'}),
                    'qr_image': forms.FileInput(attrs={'class':'form-control'}),}