from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q
from .models import Crop, Transaction, Listing, FarmerProfile


# --- 1. Public Marketplace & Authentication ---
def home(request):
    return render(request, 'farm/home.html')


def marketplace(request):
    query = request.GET.get('q', '')
    listings = Listing.objects.filter(is_available=True).order_by('-created_at')
    if query:
        listings = listings.filter(
            Q(crop_name__icontains=query) | Q(location__icontains=query)
        )
    return render(request, 'farm/marketplace.html', {'listings': listings, 'query': query})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'farm/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'farm/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('marketplace')


# --- 2. Farmer Summary Dashboard ---

@login_required(login_url='login')
def dashboard(request):
    crops = Crop.objects.filter(farmer=request.user)
    active_crops_count = crops.exclude(status='Harvested').count()

    transactions = Transaction.objects.filter(farmer=request.user)
    total_income = transactions.filter(transaction_type='Income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = transactions.filter(transaction_type='Expense').aggregate(Sum('amount'))['amount__sum'] or 0
    net_profit = total_income - total_expense

    active_listings_count = Listing.objects.filter(farmer=request.user, is_available=True).count()

    context = {
        'total_crops': crops.count(),
        'active_crops': active_crops_count,
        'total_income': total_income,
        'total_expense': total_expense,
        'net_profit': net_profit,
        'active_listings': active_listings_count,
        'recent_transactions': transactions.order_by('-date', '-id')[:5],
    }
    return render(request, 'farm/dashboard.html', context)


# --- 3. Crop Management (CRUD) ---

@login_required(login_url='login')
def crops_view(request):
    if request.method == 'POST':
        Crop.objects.create(
            farmer=request.user,
            name=request.POST.get('name'),
            planting_date=request.POST.get('planting_date'),
            expected_harvest=request.POST.get('expected_harvest'),
            status=request.POST.get('status', 'Planted'),
        )
        return redirect('crops')

    crops = Crop.objects.filter(farmer=request.user).order_by('-planting_date')
    return render(request, 'farm/crops.html', {'crops': crops})

@login_required(login_url='login')
def update_crop_status(request, pk):
    crop = get_object_or_404(Crop, pk=pk, farmer=request.user)
    if request.method == 'POST':
        crop.status = request.POST.get('status')
        crop.save()
    return redirect('crops')

@login_required(login_url='login')
def delete_crop(request, pk):
    crop = get_object_or_404(Crop, pk=pk, farmer=request.user)
    crop.delete()
    return redirect('crops')


# --- 4. Expense & Income Tracking ---

@login_required(login_url='login')
def transactions_view(request):
    if request.method == 'POST':
        crop_id = request.POST.get('crop')
        crop = Crop.objects.filter(pk=crop_id, farmer=request.user).first() if crop_id else None

        Transaction.objects.create(
            farmer=request.user,
            crop=crop,
            title=request.POST.get('title'),
            transaction_type=request.POST.get('transaction_type'),
            amount=request.POST.get('amount'),
        )
        return redirect('transactions')

    transactions = Transaction.objects.filter(farmer=request.user).order_by('-date', '-id')
    crops = Crop.objects.filter(farmer=request.user)
    return render(request, 'farm/transactions.html', {'transactions': transactions, 'crops': crops})

@login_required(login_url='login')
def delete_transaction(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, farmer=request.user)
    transaction.delete()
    return redirect('transactions')


# --- 5. Farmer Marketplace Listings ---

@login_required(login_url='login')
def my_listings_view(request):
    if request.method == 'POST':
        Listing.objects.create(
            farmer=request.user,
            crop_name=request.POST.get('crop_name'),
            quantity=request.POST.get('quantity'),
            price=request.POST.get('price'),
            location=request.POST.get('location'),
            contact_phone=request.POST.get('contact_phone'),
        )
        return redirect('my_listings')

    listings = Listing.objects.filter(farmer=request.user).order_by('-created_at')
    return render(request, 'farm/my_listings.html', {'listings': listings})

@login_required(login_url='login')
def toggle_listing(request, pk):
    listing = get_object_or_404(Listing, pk=pk, farmer=request.user)
    listing.is_available = not listing.is_available
    listing.save()
    return redirect('my_listings')

@login_required(login_url='login')
def delete_listing(request, pk):
    listing = get_object_or_404(Listing, pk=pk, farmer=request.user)
    listing.delete()
    return redirect('my_listings')

# --- 6. Farmer Profile Management ---

@login_required(login_url='login')
def profile_view(request):
    profile, created = FarmerProfile.objects.get_or_create(user=request.user)
    password_form = PasswordChangeForm(request.user)

    if request.method == 'POST':
        if 'update_profile' in request.POST:
            request.user.first_name = request.POST.get('first_name', '')
            request.user.last_name = request.POST.get('last_name', '')
            request.user.email = request.POST.get('email', '')
            request.user.save()

            profile.phone = request.POST.get('phone', '')
            profile.location = request.POST.get('location', '')
            profile.save()

            messages.success(request, 'Profile details updated successfully!')
            return redirect('profile')

        elif 'change_password' in request.POST:
            password_form = PasswordChangeForm(request.user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Password changed successfully!')
                return redirect('profile')

    return render(request, 'farm/profile.html', {
        'profile': profile,
        'password_form': password_form
    })

@login_required(login_url='login')
def delete_account(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        return redirect('home')
    return redirect('profile')
