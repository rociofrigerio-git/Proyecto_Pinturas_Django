from django.contrib import admin

from pinturas.models import Usuario
from pinturas.models import Estilo
from pinturas.models import Pintura
from pinturas.models import Historial

class UsuarioAdmin(admin.ModelAdmin):
    list_display=['nombre_usuario','password_usuario']
# Register your models here.
admin.site.register(Usuario, UsuarioAdmin)

class EstiloAdmin(admin.ModelAdmin):
    list_display=['nombre_estilo']
# Register your models here.
admin.site.register(Estilo, EstiloAdmin)


class PinturaAdmin(admin.ModelAdmin):
    list_display=['titulo_pintura','estilo','precio_pintura']
# Register your models here.
admin.site.register(Pintura, PinturaAdmin)


class HistorialAdmin(admin.ModelAdmin):
    list_display=['usuario','descripcion_historial','tabla_afectada_historial','fecha_hora_historial']
# Register your models here.
admin.site.register(Historial, HistorialAdmin)
