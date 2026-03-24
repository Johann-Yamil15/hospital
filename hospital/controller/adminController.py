from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

# IMPORTACIONES CORREGIDAS (Basadas en tu carpeta 'model' y sus archivos)
from hospital.model.users import User
from hospital.model.doctors import Doctor
from hospital.model.specialties import Specialty

def admin_dashboard_view(request):
    # Obtenemos los doctores para mostrarlos en la tabla
    doctors_list = Doctor.objects.all()
    return render(request, 'admin_dashboard.html', {'doctors': doctors_list})

def save_doctor_view(request, doctor_id=None):
    if request.method == 'POST':
        full_name = request.POST.get('fullName', '')
        specialty_name = request.POST.get('specialty', '')
        license_number = request.POST.get('license', '')
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        # Añadimos un valor por defecto para la tarifa (ya que tu BD lo exige)
        consultation_fee = request.POST.get('fee', 50.00) 

        names = full_name.split(' ', 1)
        first_name = names[0] if len(names) > 0 else ''
        last_name = names[1] if len(names) > 1 else ''

        # Obtener o crear la especialidad
        specialty, created = Specialty.objects.get_or_create(name=specialty_name)

        if doctor_id:
            # --- EDITAR DOCTOR EXISTENTE ---
            doctor = get_object_or_404(Doctor, id=doctor_id)
            user = doctor.user # Relación con el modelo User
            
            user.first_name = first_name
            user.last_name = last_name
            if password: 
                user.set_password(password)
            user.save()

            doctor.specialty = specialty
            doctor.license_number = license_number
            doctor.consultation_fee = consultation_fee
            doctor.save()
            messages.success(request, 'Doctor actualizado exitosamente.')

        else:
            # --- AGREGAR NUEVO DOCTOR ---
            if User.objects.filter(username=username).exists():
                messages.error(request, 'El nombre de usuario ya está en uso.')
                return redirect('admin_dashboard')

            # Crear usuario base (tu campo 'role' está aquí)
            user = User.objects.create_user(
                username=username,
                email=username, # Usamos el username como email para cumplir el NOT NULL
                password=password,
                first_name=first_name,
                last_name=last_name,
                role='doctor' # Asignamos directamente el rol
            )
            
            # Crear el doctor (Ya no intentamos crear UserProfile)
            Doctor.objects.create(
                user=user, 
                specialty=specialty, 
                license_number=license_number,
                consultation_fee=consultation_fee
            )
            messages.success(request, 'Doctor agregado exitosamente.')

    return redirect('admin_dashboard')