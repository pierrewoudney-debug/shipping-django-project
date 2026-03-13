from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm

from .models import Package
from .forms import PackageForm


# HOME
def home(request):
    return render(request, 'home.html')


# DASHBOARD
@login_required
def dashboard(request):
    total_packages = Package.objects.count()
    en_route = Package.objects.filter(status="En route").count()
    delivered = Package.objects.filter(status="Livré").count()

    context = {
        'total_packages': total_packages,
        'en_route': en_route,
        'delivered': delivered
    }

    return render(request, 'dashboard.html', context)


# PACKAGE LIST + SEARCH
@login_required
def package_list(request):
    query = request.GET.get('q')

    if query:
        packages = Package.objects.filter(client_name__icontains=query)
    else:
        packages = Package.objects.all()

    return render(request, 'package_list.html', {'packages': packages})


@login_required
def add_package(request):
    if request.method == 'POST':
        form = PackageForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/packages/')
        else:
            print(form.errors)  # ap montre erè yo nan terminal

    else:
        form = PackageForm()

    return render(request, 'add_package.html', {'form': form})

# EDIT PACKAGE
@login_required
def edit_package(request, pk):
    package = get_object_or_404(Package, pk=pk)

    if request.method == 'POST':
        form = PackageForm(request.POST, instance=package)
        if form.is_valid():
            form.save()
            return redirect('package_list')
    else:
        form = PackageForm(instance=package)

    return render(request, 'edit_package.html', {'form': form})


# DELETE PACKAGE
@login_required
def delete_package(request, pk):
    package = get_object_or_404(Package, pk=pk)

    if request.method == 'POST':
        package.delete()
        return redirect('package_list')

    return render(request, 'delete_package.html', {'package': package})


# LOGIN
class CustomLoginView(LoginView):
    template_name = 'login.html'


# LOGOUT
class CustomLogoutView(LogoutView):
    next_page = '/'


# REGISTER
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})