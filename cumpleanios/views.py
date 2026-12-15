from datetime import date, datetime
from django.shortcuts import render


def calcular_cumpleanios(request):
    contexto = {}

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento', '')

        if nombre and fecha_nacimiento_str:
            try:
                fecha_nac = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
            except ValueError:
                contexto['error'] = 'La fecha de nacimiento no es válida.'
                contexto['nombre'] = nombre
                return render(request, 'cumpleanios/index.html', contexto)

            hoy = date.today()

            if fecha_nac > hoy:
                contexto['error'] = 'La fecha de nacimiento no puede ser mayor a la fecha actual.'
                contexto['nombre'] = nombre
                return render(request, 'cumpleanios/index.html', contexto)

            edad = hoy.year - fecha_nac.year
            if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
                edad -= 1

            es_cumpleanios = (hoy.day == fecha_nac.day) and (hoy.month == fecha_nac.month)

            contexto.update({
                'procesado': True,
                'nombre': nombre,
                'edad': edad,
                'es_cumpleanios': es_cumpleanios,
                'cuenta_regresiva': list(range(edad, -1, -1)) if es_cumpleanios else [],
            })

    return render(request, 'cumpleanios/index.html', contexto)