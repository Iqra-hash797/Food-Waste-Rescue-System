from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm, DonationForm
from .models import Donation

def home(request):
    latest = Donation.objects.filter(is_claimed=False).order_by("-created_at")[:3]
    return render(request, "home.html", {"latest": latest})

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "form_page.html", {"form": form, "heading": "Create an account"})

@login_required
def dashboard(request):
    my_donations = Donation.objects.filter(donor=request.user).order_by("-created_at")
    my_claims = Donation.objects.filter(claimed_by=request.user).order_by("-created_at")
    return render(request, "dashboard.html", {
        "my_donations": my_donations,
        "my_claims": my_claims,
    })

@login_required
def add_donation(request):
    if request.method == "POST":
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.save()
            messages.success(request, "Food donation added successfully.")
            return redirect("dashboard")
    else:
        form = DonationForm()
    return render(request, "form_page.html", {"form": form, "heading": "Add a food donation"})

def donation_list(request):
    query = request.GET.get("q", "").strip()
    donations = Donation.objects.filter(is_claimed=False).order_by("-created_at")
    if query:
        donations = donations.filter(
            Q(food_name__icontains=query) |
            Q(pickup_address__icontains=query) |
            Q(description__icontains=query)
        )
    return render(request, "donation_list.html", {"donations": donations, "query": query})

@login_required
def claim_donation(request, pk):
    donation = get_object_or_404(Donation, pk=pk, is_claimed=False)
    if donation.donor == request.user:
        messages.error(request, "You cannot claim your own donation.")
    else:
        donation.is_claimed = True
        donation.claimed_by = request.user
        donation.save()
        messages.success(request, "Donation claimed. Please contact the donor to arrange pickup.")
    return redirect("donation_list")

@login_required
def delete_donation(request, pk):
    donation = get_object_or_404(Donation, pk=pk, donor=request.user)
    if request.method == "POST":
        donation.delete()
        messages.success(request, "Donation deleted.")
    return redirect("dashboard")
