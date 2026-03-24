from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/')
def patient_dashboard_view(request):
    context = {
        'paciente': request.user,
        'citas_pendientes': 2,
        'citas_completadas': 5,
        'total_recetas': 3,
        'total_citas': 7,
        'citas': [
            {'id': 1, 'especialidad': 'Cardiología', 'doctor': 'Dra. Ana Rodríguez', 'fecha': '2026-04-10', 'hora': '10:00', 'estado': 'confirmada'},
            {'id': 2, 'especialidad': 'Medicina General', 'doctor': 'Dr. Juan Martínez', 'fecha': '2026-04-15', 'hora': '09:00', 'estado': 'pendiente'},
        ]
    }
    return render(request, 'dashboard.html', context)