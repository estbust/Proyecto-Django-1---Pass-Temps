from django import forms
from .models import Post, Profile, Group

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Comparte tu último proyecto, afición o descubrimiento con la comunidad...'}),
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'image', 'hobbies']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Escribe algo sobre ti para que otros te conozcan...'}),
            'image': forms.FileInput(attrs={'placeholder': 'Sube una imagen de perfil para que otros te reconozcan.'}),
            'hobbies': forms.TextInput(attrs={'placeholder': 'Di tus aficiones favoritas para que otros puedan conocerte.'}),
        }

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Grupos de lectura'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': '¿De qué trata este grupo?'}),
        }