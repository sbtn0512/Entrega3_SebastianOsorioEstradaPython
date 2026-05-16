from django.urls import path
from core.views import login_view, menu_view, logout_view, vender_juego, mis_ventas, alquilar_juegos, comprar_juego, aprobar_juegos, crear_juego, estadisticas, aceptar_venta, confirmar_alquiler, aceptar_venta_juego, acerca_de_mi, aprobar_juego, aprobar_juegos, listar_usuarios, crear_usuario, editar_usuario, eliminar_usuario

app_name = "core"

urlpatterns = [
    path("", login_view, name="login"),
    path("menu/", menu_view, name="menu"),
    path("logout/", logout_view, name="logout"),
    path("vender/", vender_juego, name="vender"),
    path("ventas/", mis_ventas, name="ventas"),
    path("aceptar-venta/<int:juego_id>/", aceptar_venta, name="aceptar_venta"),
    path("alquilar/", alquilar_juegos, name="alquilar"),
    path("confirmar-alquiler/<int:juego_id>/<int:dias>/", confirmar_alquiler, name="confirmar_alquiler"),
    path("comprar/", comprar_juego, name="comprar"),
    path('aceptar-venta-juego/<int:juego_id>/', aceptar_venta_juego, name='aceptar_venta_juego'),
    path("crear/", crear_juego, name="crear"),
    path('acerca-de-mi/', acerca_de_mi, name='acerca_de_mi'),
    path('aprobar/', aprobar_juegos, name='aprobar'),
    path('aprobar-juego/<int:juego_id>/', aprobar_juego, name='aprobar_juego'),
    path("estadisticas/", estadisticas, name="estadisticas"),
    path("usuarios/",listar_usuarios,name="listar_usuarios"),
    path("usuarios/crear/",crear_usuario,name="crear_usuario"),
    path("usuarios/editar/<int:usuario_id>/",editar_usuario,name="editar_usuario"),
    path("usuarios/eliminar/<int:usuario_id>/",eliminar_usuario,name="eliminar_usuario"),
]
