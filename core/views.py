from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario, Videojuego
from django.contrib import messages

opciones = {
    "cliente": [
        {"titulo": "Vender Juego", "icono": "🎯", "url": "core:vender"},
        {"titulo": "Revisar Mis Ventas", "icono": "🛒", "url": "core:ventas"},
        {"titulo": "Alquilar Juego", "icono": "👤", "url": "core:alquilar"},
        {"titulo": "Comprar Juego", "icono": "📞", "url": "core:comprar"}]
    # ],
    # "vendedor": [
    #     {"titulo": "Aprobar Juegos", "icono": "💰", "url": "core:aprobar"},
    #     {"titulo": "Añadir Inventario", "icono": "📦", "url": "core:crear"},
    #     {"titulo": "Ver Inventario", "icono": "📦", "url": "core:inventario"}
    # ],
    # "admin": [
    #     {"titulo": "Usuarios", "icono": "👥", "url": "core:usuarios"},
    #     {"titulo": "Reportes", "icono": "📊", "url": "core:reportes"},
    #     {"titulo": "Configuración", "icono": "⚙️", "url": "core:configuracion"}
    # ]
}

def login_view(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario").lower()
        clave = request.POST.get("clave")

        try:
            user = Usuario.objects.get(usuario=usuario, clave=clave)

            # Guardar sesión
            request.session["usuario"] = user.usuario
            request.session["rol"] = user.rol

            return redirect("core:menu")

        except Usuario.DoesNotExist:
            return render(request, "login.html", {
                "error": "⚠️ Usuario o contraseña incorrectos"
            })

    return render(request, "login.html")

def menu_view(request):
    usuario = request.session.get("usuario")
    rol = request.session.get("rol")

    if not usuario:
        return redirect("core:login")

    return render(request, "menu.html", {
        "usuario": usuario,
        "rol": rol,
        "opciones": opciones.get(rol, [])
    })
    
def logout_view(request):
    request.session.flush()
    return redirect("core:login")

def vender_juego(request):
    usuario = request.session.get("usuario")
    user = Usuario.objects.get(usuario=usuario)
    rol = request.session.get("rol")
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        anio = request.POST.get("anio")
        genero = request.POST.get("genero")
        plataforma = request.POST.get("plataforma")
        online = request.POST.get("online") == "on"

        # 🔥 GUARDAR EN BD
        Videojuego.objects.create(
            nombre=nombre,
            anio=anio,
            genero=genero,
            plataforma=plataforma,
            cuenta_online=online,
            ingreso_sistema=False  # queda pendiente de aprobación
        )
        carrito = user.carrito_pendiente
        carrito.append(nombre)

        user.carrito_pendiente = carrito
        user.save()

        return render(request, "vender.html", {
            "success": f"🎮 {nombre} enviado para revisión",
            "usuario": usuario,
            "rol": rol,
            "opciones": opciones.get(rol, [])
        })
    return render(request, "vender.html",{
        "usuario": usuario,
        "rol": rol,
        "opciones": opciones.get(rol, [])
    })


def mis_ventas(request):
    usuario_session = request.session.get("usuario")
    user = Usuario.objects.get(usuario=usuario_session)
    rol = request.session.get("rol")
    resultado = []

    for nombre in user.carrito_pendiente:
        juego = Videojuego.objects.filter(nombre=nombre).first()

        resultado.append({
            "id": juego.id if juego else None,
            "nombre": nombre,
            "aprobado": juego.ingreso_sistema if juego else False,
            "precio": juego.precio if juego else 0
        })

    return render(request, "mis_ventas.html", {
        "usuario": user.usuario,
        "juegos": resultado,
        "rol": rol,
        "opciones": opciones.get(rol, [])
    })
    
def aceptar_venta(request, juego_id):
    usuario_session = request.session.get("usuario")
    user = Usuario.objects.get(usuario=usuario_session)

    juego = Videojuego.objects.get(id=juego_id)

    if juego.ingreso_sistema:
        juego.existencias += 1
        juego.save()

        carrito = user.carrito_pendiente

        if juego.nombre in carrito:
            carrito.remove(juego.nombre)

        user.carrito_pendiente = carrito
        user.save()

        # ✅ MENSAJE ÉXITO
        messages.success(request, "✅ Venta realizada con éxito")

    else:
        # ❌ MENSAJE ERROR
        messages.error(request, "❌ El juego aún no ha sido aprobado")

    return redirect("core:ventas")

def alquilar_juegos(request):
    usuario_session = request.session.get("usuario")
    user = Usuario.objects.get(usuario=usuario_session)
    rol = request.session.get("rol")

    tipo = request.GET.get("tipo", "nombre")
    valor = request.GET.get("valor", "")

    juegos = Videojuego.objects.all()
    for juego in juegos:
        juego.precio_dia = round(juego.precio * 0.05)

    if tipo and valor:
        if tipo == "nombre":
            if len(valor) >= 3:
                juegos = juegos.filter(nombre__icontains=valor)
            else:
                juegos = []
        elif tipo == "genero":
            juegos = juegos.filter(genero=valor)
        elif tipo == "plataforma":
            juegos = juegos.filter(plataforma=valor)
        elif tipo == "online":
            juegos = juegos.filter(cuenta_online=(valor == "true"))

    generos = Videojuego.objects.values_list("genero", flat=True).distinct()
    plataformas = Videojuego.objects.values_list("plataforma", flat=True).distinct()

    return render(request, "alquilar.html", {
        "juegos": juegos,
        "tipo": tipo,
        "valor": valor,
        "generos": generos,
        "plataformas": plataformas,
        "usuario": user.usuario,
        "rol": rol,
        "opciones": opciones.get(rol, [])
    })
    
def confirmar_alquiler(request, juego_id, dias):

    juego = Videojuego.objects.get(id=juego_id)

    if juego.existencias <= 0:
        messages.error(request, "❌ Juego no disponible")
        return redirect("core:alquilar")

    # 💰 calcular total
    total = int(dias * (juego.precio * 0.05))

    # 🔻 descontar inventario
    juego.existencias -= 1
    juego.save()

    messages.success(request, f"✅ Reserva realizada por ${total:,}")

    return redirect("core:alquilar")

def comprar_juego(request):
    usuario_session = request.session.get("usuario")
    user = Usuario.objects.get(usuario=usuario_session)
    rol = request.session.get("rol")

    tipo = request.GET.get("tipo", "nombre")
    valor = request.GET.get("valor", "")
    
    juegos = Videojuego.objects.all()

    if tipo and valor:

        if tipo == "nombre":
            if len(valor) >= 3:
                juegos = juegos.filter(nombre__icontains=valor)
            else:
                juegos = []

        elif tipo == "genero":
            juegos = juegos.filter(genero=valor)

        elif tipo == "plataforma":
            juegos = juegos.filter(plataforma=valor)

        elif tipo == "online":
            juegos = juegos.filter(cuenta_online=(valor == "true"))

    for juego in juegos:
        juego.precio_venta = round(juego.precio)

    generos = Videojuego.objects.values_list("genero", flat=True).distinct()
    plataformas = Videojuego.objects.values_list("plataforma", flat=True).distinct()

    return render(request, "comprar.html", {
        "juegos": juegos,
        "tipo": tipo,
        "valor": valor,
        "generos": generos,
        "plataformas": plataformas,
        "usuario": user.usuario,
        "rol": rol,
        "opciones": opciones.get(rol, [])
    })
    
def aceptar_venta_juego(request, juego_id):

    juego = get_object_or_404(Videojuego, id=juego_id)

    if juego.existencias > 0:
        juego.existencias -= 1
        juego.save()

        messages.success(request, "✅ Compra realizada con éxito")
    else:
        messages.error(request, "❌ Juego sin stock")

    return redirect("core:comprar")

def aprobar_juegos(request):
    return render(request, "aprobar.html")

def crear_juego(request):
    return render(request, "crear.html")

def ver_inventario(request):
    return render(request, "inventario.html")