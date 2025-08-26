from django.urls import path
from .views import register_view, login_view, home_view, staff_dashboard, customer_dashboard, deactivate_user, \
    activate_user, viewer_dashboard

urlpatterns = [
    path('', login_view, name='login'),
    path('register/', register_view, name= 'register'),
    path('login/', login_view, name= 'login'),
    path('home/', home_view, name= 'home'),
    path('customer_dashboard/', customer_dashboard, name='customer_dashboard'),
    path('staff_dashboard/', staff_dashboard, name='staff_dashboard'),
    path('viewer_dashboard/', viewer_dashboard, name='viewer_dashboard'),
    path("staff/deactivate/<int:user_id>/", deactivate_user, name="deactivate_user"),
    path("staff/activate/<int:user_id>/", activate_user, name="activate_user"),

]