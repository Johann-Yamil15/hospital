from django.shortcuts import render

def doctor_dashboard_view(request):
    return render(request, 'doctor_dashboard.html')