from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, permission_required
from .forms import RegisterForm
from django.contrib.auth.models import User, Group, Permission


def Index(request):
    return render(request, 'accounts/index.html')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            group = form.cleaned_data['group']
            user.groups.add(group)
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        uname = request.POST['username']
        pwd = request.POST['password']
        user = authenticate(username=uname, password=pwd)
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'accounts/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    group = request.user.groups.first()
    return render(request, f'accounts/dashboard_admin.html')

@login_required
@permission_required('auth.change_permission', raise_exception=True)
def assign_permissions_view(request):
    users = User.objects.all()
    permissions = Permission.objects.all()
    groups = Group.objects.all()

    if request.method == 'POST':
        user_id = request.POST['user']
        permission_ids = request.POST.getlist('permissions')
        group_id = request.POST['group']

        user = User.objects.get(id=user_id)
        group = Group.objects.get(id=group_id)
        user.groups.clear()
        user.groups.add(group)

        user.user_permissions.set(permission_ids)
        return redirect('assign_permissions')

    return render(request, 'accounts/assign_permissions.html', {
        'users': users,
        'permissions': permissions,
        'groups': groups
    })
