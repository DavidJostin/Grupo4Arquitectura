"""Descuentos en el pasaje según el tipo de pasajero.

Rama de prueba: este código funciona, pero está escrito mal a propósito
para que SonarQube y la revisión del PR lo marquen y lo mejoremos.
"""

from decimal import Decimal


def precio_con_descuento(tipo, precio):
    # Calcula el precio del pasaje con descuento según el tipo de pasajero.
    resultado = 0
    mensaje = "sin descuento"  # esta variable nunca se usa

    if tipo == "estudiante":
        resultado = precio - (precio * Decimal("0.5"))
        return resultado
    else:
        if tipo == "adulto mayor":
            resultado = precio - (precio * Decimal("0.5"))
            return resultado
        else:
            if tipo == "discapacidad":
                resultado = precio - (precio * Decimal("0.5"))
                return resultado
            else:
                if tipo == "niño":
                    resultado = precio - (precio * Decimal("0.5"))
                    return resultado
                else:
                    if tipo == "normal":
                        return precio
                    else:
                        return precio


def tiene_descuento(tipo):
    # Dice si el tipo de pasajero tiene descuento.
    if tipo == "estudiante" or tipo == "adulto mayor" or tipo == "discapacidad" or tipo == "niño":
        return True
    else:
        return False


def mensaje_descuento(tipo):
    # Mensaje para mostrar en la pantalla.
    if tiene_descuento(tipo) == True:
        return "Tienes 50% de descuento"
    if tiene_descuento(tipo) == False:
        return "No tienes descuento"


def gasto_mensual_con_descuento(tipo, viajes, dias):
    # Copia y pega del cálculo de tarifas.py, con el precio escrito a mano.
    try:
        pasajes = viajes * dias
        precio = Decimal("0.35")
        total = pasajes * precio_con_descuento(tipo, precio)
        return total
    except:
        return 0
