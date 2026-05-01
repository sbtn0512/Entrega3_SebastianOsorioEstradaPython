from django.urls import path
from core.views import login_view, menu_view, logout_view, vender_juego, mis_ventas, alquilar_juegos, comprar_juego, aprobar_juegos, crear_juego, ver_inventario, aceptar_venta, confirmar_alquiler, aceptar_venta_juego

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
    path("aprobar/", aprobar_juegos, name="aprobar"),
    path("crear/", crear_juego, name="crear"),
    path("inventario/", ver_inventario, name="inventario"),
]
