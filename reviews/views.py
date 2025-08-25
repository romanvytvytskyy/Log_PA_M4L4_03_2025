from django.shortcuts import render, redirect
from .models import Review
from django.contrib.auth.decorators import login_required
from .forms import ReviewForm

from django.views import generic
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy

# Create your views here.
def review_list(request):
    reviews = Review.objects.all()
    context = {
        'reviews':reviews
    }
    return render(request, 'reviews/review_list.html', context)


@login_required
def add_review(request):
    if request.method =='POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.author = request.user
            review.save()
            return redirect('review_list')
    else:
        form = ReviewForm()
    
    context = {
        'form':form
        }
    return render(
        request, 
        'reviews/add_review.html',
        context
        )
    
class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/register.html'