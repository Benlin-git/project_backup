from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import Group, User

from .models import Profile

# ----------------- Registration -----------------
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        role = request.POST.get('role', 'User')  # default role

        if password1 != password2:
            return render(request, 'users/register.html', {'error': 'Passwords do not match'})

        user = User.objects.create_user(username=username, email=email, password=password1)

        # Assign groups
        if role.lower() == 'staff':
            user.is_staff = True
            group, _ = Group.objects.get_or_create(name='Staff')
        elif role.lower() == 'artist':
            group, _ = Group.objects.get_or_create(name='Artist')
        else:
            group, _ = Group.objects.get_or_create(name='User')

        user.save()
        user.groups.add(group)

        # Create profile entry
        Profile.objects.create(user=user, role=role)

        return redirect('login')

    return render(request, 'users/register.html')

# ----------------- Login -----------------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back {username}")

                # Redirect based on group
                if user.is_superuser:
                    return redirect('/admin/')
                elif user.groups.filter(name="Staff").exists():
                    return redirect('staff_dashboard')
                elif user.groups.filter(name="User").exists():
                    return redirect('customer_dashboard')
                elif user.groups.filter(name="Artist").exists():
                    return redirect('viewer_dashboard')
                else:
                    messages.error(request, "Your account has no role assigned.")
                    return redirect('login')
            else:
                messages.error(request, "Invalid credentials")
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {'form': form})

# ----------------- Home -----------------
@login_required
def home_view(request):
    return HttpResponse(f"<h1>Welcome, {request.user.username}!</h1>")

# ----------------- Dashboards -----------------
@login_required
def customer_dashboard(request):
    if not request.user.groups.filter(name='User').exists():
        return render(request, 'users/403.html', status=403)
    return render(request, 'users/customer_dashboard.html')

@login_required
def viewer_dashboard(request):
    if not request.user.groups.filter(name='Artist').exists():
        return render(request, 'users/403.html', status=403)
    return render(request, 'users/viewer_dashboard.html')

# ----------------- Staff Management -----------------
def is_staff(user):
    return user.groups.filter(name="Staff").exists() or user.is_superuser

@login_required
@user_passes_test(is_staff)
# def staff_dashboard(request):
#     # profiles = Profile.objects.select_related("user").all()
#     profiles = Profile.objects.filter(group__name='Viewer')   # or "User" if that's your group name
#     return render(request, "users/staff_dashboard.html", {"profiles": profiles})
def staff_dashboard(request):
    profiles = Profile.objects.filter(user__groups__name__in=['Artist', 'User'])
    return render(request, "users/staff_dashboard.html", {"profiles": profiles})


@login_required
@user_passes_test(is_staff)
def approve_user(request, user_id):
    profile = get_object_or_404(Profile, user_id=user_id)
    profile.approved = True
    profile.save()
    return redirect("staff_dashboard")

@login_required
@user_passes_test(is_staff)
def delete_inactive(request, user_id):
    user = get_object_or_404(User, id=user_id, is_active=False)
    user.delete()
    return redirect("staff_dashboard")

@login_required
@user_passes_test(is_staff)
def deactivate_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if not user.is_superuser:  # prevent locking admin
        user.is_active = False
        user.save()
    return redirect("staff_dashboard")

@login_required
@user_passes_test(is_staff)
def activate_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_active = True
    user.save()
    return redirect("staff_dashboard")