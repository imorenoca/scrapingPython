"""Extraer de la página web la fecha de actualización"""


import requests
from bs4 import BeautifulSoup


def obtener_fecha():
    """Obtiene la fecha de actualización de la página web"""
    url = ('https://www.sspa.juntadeandalucia.es/servicioandaluzdesalud'
           '/profesionales/ofertas-de-empleo/oferta-de-empleo-publico'
           '-puestos-base/convocatorias-oep-2025/cuadro-de-evolucion'
           '/tecnicoa-especialista-en-informatica')
    respuesta = requests.get(url, timeout=10)

    if respuesta.status_code == 200:
        soup = BeautifulSoup(respuesta.text, 'html.parser')
        fecha = soup.find('span',
                          class_='field--name-sas'
                          '-xfecha-actualizacion-dt').get_text()
        print(fecha)
    else:
        print(f"Error. Código de estado: {respuesta.status_code}")


if __name__ == '__main__':
    obtener_fecha()
    input("Presiona Enter para salir...")
