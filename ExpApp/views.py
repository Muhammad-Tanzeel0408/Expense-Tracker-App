from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Expense
from .forms import ExpenseForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
import re

EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
PASSWORD_REGEX = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[\W_]).{8,}$'


def features(request):
    return render(request, 'myapp/features.html')


def contact(request):
    return render(request, 'myapp/contact.html')


@login_required(login_url='login')
def dashboard(request):
    return render(request, 'myapp/dashboard.html')


@login_required(login_url='login')
def reports(request):
    return render(request, 'myapp/reports.html')


@login_required(login_url='login')
def settings(request):
    return render(request, 'myapp/settings.html')


def home(request):
    return render(request, 'myapp/home.html')


def about(request):
    return render(request, 'myapp/about.html')


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email'].lower()
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        # Validation of Email using regular expression
        if not re.match(EMAIL_REGEX, email):
            messages.error(request, 'Invalid email format.')
            return redirect('signup')
        # validation of Password using regular expressions
        if not re.match(PASSWORD_REGEX, password):
            messages.error(
                request, 'Password must be at least 8 characters and include a number, uppercase letter, and symbol.')
            return redirect('signup')

        # if password not matched
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('signup')

        # Check if email and username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('signup')

        user = User.objects.create_user(
            username=username, email=email, password=password)
        login(request, user)
        return redirect('home')
    return render(request, 'myapp/signup.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(
                request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                redirect_url = request.GET.get('next', 'home')
                return redirect(redirect_url)
            else:
                messages.error(request, 'Invalid credentials')
        except ObjectDoesNotExist:
            messages.error(request, 'User does not exist')
    else:
        if 'next' in request.GET:
            messages.warning(
                request, "You must log in or register to view that page.")

    return render(request, 'myapp/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def profile_view(request):
    return render(request, 'myapp/myprofile.html')


@login_required(login_url='login')
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    if not expenses:
        messages.info(request, 'No expenses found.')
    return render(request, 'myapp/expenses.html', {'expenses': expenses})


@login_required(login_url='login')
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'myapp/add_expense.html', {'form': form})


@login_required
def edit_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'myapp/edit_expense.html', {'form': form})


@login_required
def delete_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    if request.method == 'POST':
        expense.delete()
        return redirect('expense_list')
    return render(request, 'myapp/delete_expense.html', {'expense': expense})
