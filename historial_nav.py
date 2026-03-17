mi_navegacion = [ "google.com", "uniminuto.edu", "Error 404: Campus Virtual", "github.com", "stackoverflow.com" ]

def retroceder(mi_navegacion, pasos):

    # hacemos esta condicion en caso de que ya no hayan pasos por recorrer o mi_navegacion este vacia. 
    if pasos == 0 or len(mi_navegacion) == 0:
        return mi_navegacion

    nav = mi_navegacion[-1]  # esta variable mira la última página

    # encontramos Error 404 
    if "Error 404" in nav:
        print("Se encontró una página de Error 404. Retroceso detenido.")
        return mi_navegacion

    # eliminar la última página de la lista mi_navegacion 
    eliminada = mi_navegacion.pop()
    print("Retrocediendo desde:", eliminada)

    # llamamos a la funcion recursiva la cual es retroceder 
    return retroceder(mi_navegacion,  pasos - 1)

# probamos la funcion de retroceder en 3 pasos 
resultado = retroceder(mi_navegacion, 3)

print("Historial final:", resultado)
