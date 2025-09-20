""" Obtener HTML de una página web"""
from urllib.request import urlopen


html = urlopen('https://www.sspa.juntadeandalucia.es/'
               'servicioandaluzdesalud/profesionales/'
               'ofertas-de-empleo/oferta-de-empleo-'
               'publico-puestos-base/convocatorias-oep-2025'
               '/cuadro-de-evolucion/tecnicoa-especialista-en-informatica')
print(html.read())
html.close()
