from django.contrib import admin
from mainApp.models import Peliculas, Funcion, Ventas   

class PeliculasForm(admin.ModelAdmin):
    list_display = ['nombre', 'anio', 'director']

class FuncionForm(admin.ModelAdmin):
   list_display = ['pelicula', 'fecha', 'hora', 'asientos_vendidos', 'sala']

class VentasForm(admin.ModelAdmin):
    list_display = ['funcion', 'cliente', 'entradas', 'total_original', 'total_final']


admin.site.register(Peliculas, PeliculasForm)   
admin.site.register(Funcion, FuncionForm)   
admin.site.register(Ventas, VentasForm) 
