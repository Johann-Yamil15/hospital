import json
from django.shortcuts import render
from django.http import JsonResponse

# 👇 IMPORTANTE: Importamos la Clase 'User' en mayúscula, no el archivo 'users'
from hospital.model.users import User 

def register_view(request):
    if request.method == 'POST':
        try:
            # Parsear el JSON enviado desde el frontend
            data = json.loads(request.body)
            
            full_name = data.get('fullName', '').strip()
            email = data.get('email', '').strip()
            phone = data.get('phone', '').strip()
            password = data.get('password', '')
            
            # 👇 Usamos la Clase 'User'
            if User.objects.filter(email=email).exists():
                return JsonResponse({'error': 'Este correo ya está registrado'}, status=400)
            
            # Dividir el nombre completo en first_name y last_name
            name_parts = full_name.split(' ', 1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ''

            # 👇 Usamos la Clase 'User'
            user = User.objects.create_user(
                username=email, 
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                role='patient' 
            )

            return JsonResponse({'mensaje': 'Registro exitoso'}, status=201)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    # Si es GET, simplemente renderizamos el HTML
    return render(request, 'register.html')