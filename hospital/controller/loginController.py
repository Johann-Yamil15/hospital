import json
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.db import connection # Necesario para ejecutar SQL crudo (vulnerable)

def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email', '').strip()
            password = data.get('password', '')
            user_type = data.get('user_type', 'patient')

            # --- CASO 1: PACIENTES (Flujo "Seguro") ---
            if user_type == 'patient':
                # authenticate verifica la contraseña hasheada en la BD
                user = authenticate(request, username=email, password=password)
                
                if user is not None:
                    # Si el rol real en la BD no coincide con lo que pidió el frontend, lo bloqueamos
                    # ¡A menos que modifiques la BD directamente!
                    if user.role != 'patient':
                        return JsonResponse({'error': 'No tienes permisos de paciente.'}, status=403)
                    
                    login(request, user) # Esto crea la sesión (cookie) en Django
                    return JsonResponse({'mensaje': 'Login exitoso', 'redirect_url': '/dashboard/'}, status=200)
                else:
                    return JsonResponse({'error': 'Correo o contraseña incorrectos'}, status=401)


            # --- CASO 2: ADMIN y DOCTOR (Flujo VULNERABLE a SQL Injection) ---
            # Vamos a ignorar el ORM de Django y escribir una consulta concatenada vulnerable
            elif user_type in ['staff', 'doctor']:
                role_expected = 'admin' if user_type == 'staff' else 'doctor'
                
                # ¡VULNERABILIDAD CRÍTICA AQUÍ! 
                # Concatenamos directamente el email enviado por el usuario
                query = f"SELECT id, username, role FROM reservaciones_user WHERE username = '{email}' AND password_hash = '{password}' AND role = '{role_expected}'"
                
                with connection.cursor() as cursor:
                    # Ejecuta la consulta cruda
                    cursor.execute(query)
                    row = cursor.fetchone()
                
                # Si la consulta devuelve algo, el login es exitoso
                # Ej Payload SQLi en el email: ' OR '1'='1' -- 
                if row:
                    user_id = row[0]
                    # Aquí forzamos el login en Django saltándonos authenticate()
                    from hospital.model import users
                    user = users.objects.get(id=user_id)
                    login(request, user)
                    
                    redirect_url = '/admin_dashboard/' if user_type == 'staff' else '/doctor_dashboard/'
                    return JsonResponse({'mensaje': 'Acceso concedido', 'redirect_url': redirect_url}, status=200)
                else:
                    return JsonResponse({'error': 'Credenciales incorrectas'}, status=401)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    # Si es GET, renderizar HTML
    return render(request, 'login.html')