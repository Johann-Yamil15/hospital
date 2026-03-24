from django.urls import path
# Importamos cada función desde su nuevo archivo en la carpeta controller
from .controller.loginController import login_view
from .controller.registerController import register_view
from .controller.dashboardController import patient_dashboard_view
from .controller.doctorController import doctor_dashboard_view
from .controller.adminController import admin_dashboard_view
from hospital.controller import adminController

urlpatterns = [
    path('', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('dashboard/', patient_dashboard_view, name='dashboard'),
    path('doctor/', doctor_dashboard_view, name='doctor_dashboard'),
    path('admin-dashboard/', admin_dashboard_view, name='admin_dashboard'),


    path('doctor/save/', adminController.save_doctor_view, name='save_doctor'),
]