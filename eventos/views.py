from django.shortcuts import render
from .models import *


def consultas(request):
    #Cambia por tu nombre y apellidos
    alumno = "Nombre y apellidos"

    # C01
    c01 = None

    # C02
    c02 = None

    # C03
    c03 = None

    # C04
    c04 = None

    # C05
    c05 = None

    # C06
    c06 = None

    # C07
    c07 = None

    # C08
    c08 = None

    # C09
    c09 = None

    # C10
    c10 = None

    contexto = {
        'alumno': alumno,
        'c01': c01,
        'c02': c02,
        'c03': c03,
        'c04': c04,
        'c05': c05,
        'c06': c06,
        'c07': c07,
        'c08': c08,
        'c09': c09,
        'c10': c10,
    }

    return render(request, 'eventos/consultas.html', contexto)