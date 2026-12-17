from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReviewForm
from .models import Review


def home(request):
    reviews = Review.objects.all().order_by("-date")
    return render(request, "html/home.html", {"reviews": reviews})


def joke_page(request):
    return render(request, "html/joke.html")


def submit_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ReviewForm()
    return render(request, "html/submit_review.html", {"form": form})


def update_review(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    if request.method == "POST":
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ReviewForm(instance=review)
    return render(request, "html/update_review.html", {"form": form})


def delete_review(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    if request.method == "POST":
        review.delete_review()
        return redirect("home")
    return render(request, "html/delete_review.html", {"review": review})
