from django.shortcuts import render, redirect
from .forms import ReviewForm
from .models import Review
from .sentiment_analyzer import analyze_sentiment

def home(request):
    return render(request, 'reviews/home.html')

def add_review(request):
    result = None

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.sentiment = analyze_sentiment(review.review_text)
            result = review.sentiment
            review.save()
            return redirect('review_list')
    else:
        form = ReviewForm()

    return render(request, 'reviews/add_review.html', {
        'form': form,
        'result': result
    })

def review_list(request):
    reviews = Review.objects.all()
    return render(request, 'reviews/review_list.html', {
        'reviews': reviews
    })