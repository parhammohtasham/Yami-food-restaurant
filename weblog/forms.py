from django import forms 



class CommentForm(forms.Form):
    name=forms.CharField( max_length=50, required=False)
    email=forms.EmailField(max_length=254, required=False)
    message=forms.CharField(widget=forms.Textarea)