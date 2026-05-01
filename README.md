# 🎮 Tienda Gamer - Plataforma de Gestión de Videojuegos

Aplicación web desarrollada con Django que permite gestionar la compra, venta y alquiler de videojuegos mediante una interfaz moderna, dinámica e interactiva.

---

## 🚀 Funcionalidades principales

### 🔍 Búsqueda y filtrado de videojuegos

* Filtro dinámico por:

  * Nombre (mínimo 3 caracteres)
  * Género (select)
  * Plataforma (select)
  * Disponibilidad online (sí/no)
* Renderizado automático del input según el tipo de filtro
* Resultados en tabla estilizada

---

### 🛒 Compra de videojuegos

* Visualización de catálogo disponible
* Modal de confirmación de compra
* Cálculo automático del precio
* Validación de disponibilidad (stock)
* Actualización de inventario tras la compra
* Mensajes dinámicos:

  * ✅ Compra exitosa
  * ❌ Cancelación

---

### 🎮 Alquiler de videojuegos

* Selección de videojuegos disponibles
* Modal interactivo para:

  * Ingresar días de alquiler
  * Calcular precio automáticamente (5% del valor por día)
* Redirección a confirmación
* Validación de días ingresados

---

### 💰 Venta de videojuegos

* Simulación de venta al sistema
* Cálculo automático del valor (85% del precio base)
* Modal de confirmación
* Mensajes dinámicos de éxito o cancelación

---

### 📊 Gestión de inventario

* Control de existencias en tiempo real
* Bloqueo de acciones si no hay stock
* Actualización automática después de compra o alquiler

---

### 🔔 Sistema de mensajes

* Integración con `Django Messages`
* Tipos de mensajes:

  * Éxito
  * Error
  * Advertencia
* Auto-ocultado con animación (3 segundos)

---

### 🧠 Interfaz dinámica (UX/UI)

* Uso de Bootstrap 5
* Diseño estilo "gamer" con efectos visuales:

  * Hover en tablas
  * Animaciones
  * Modales personalizados
* Tablas responsivas con scroll horizontal
* Inputs estilizados (tema oscuro + cyan)

---

## 🏗️ Tecnologías utilizadas

* 🐍 Python 3.13
* 🌐 Django 6
* 🎨 HTML5 + CSS3
* ⚡ JavaScript (Vanilla)
* 🎯 Bootstrap 5

---

## 📂 Estructura del proyecto

```
tienda_gamer/
│
├── core/
│   ├── views.py
│   ├── models.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── alquilar.html
│   │   ├── comprar.html
│   │   └── vender.html
│
├── static/
│   └── css/
│       └── menuStyle.css
│
├── templates/
│
└── manage.py
```

---

## ⚙️ Flujo de funcionamiento

### 🔹 Filtros

1. Usuario selecciona tipo de filtro
2. El formulario se auto-envía (`GET`)
3. Django procesa:

   ```python
   tipo = request.GET.get("tipo")
   valor = request.GET.get("valor")
   ```
4. Se aplica filtro dinámico en queryset

---

### 🔹 Compra

1. Usuario presiona **Comprar**
2. Se abre modal
3. Confirma acción
4. Se redirige a:

   ```
   /aceptar-venta_juego/<id>/
   ```
5. Se actualiza inventario
6. Se muestra mensaje de éxito

---

### 🔹 Alquiler

1. Usuario selecciona juego
2. Ingresa días
3. JS calcula:

   ```js
   total = dias * (precio * 0.05)
   ```
4. Redirección:

   ```
   /confirmar-alquiler/<id>/<dias>/
   ```

---

## 🛠️ Problemas resueltos

* ❌ Error `TemplateDoesNotExist`

* ❌ Filtros que no enviaban valor

* ❌ Select dinámico no renderizaba

* ❌ Error:

  ```
  can't multiply sequence by non-int of type 'float'
  ```

  ✔ Solucionado convirtiendo valores a numéricos

* ❌ Modales duplicados / conflictos JS

* ❌ Tabla que rompía el layout
  ✔ Solucionado con `overflow-x: auto`

* ❌ Mensajes vacíos
  ✔ Ajuste en Django Messages

---

## 🎯 Mejoras implementadas

* Uso de `onchange="this.form.submit()"` para filtros dinámicos
* Separación de lógica JS por vista
* Uso de IDs únicos en modales
* Manejo correcto de rutas dinámicas
* UI consistente en todas las vistas

---

## 📌 Recomendaciones futuras

* Implementar autenticación con `Django Auth`
* Agregar carrito de compras
* Historial de transacciones
* API REST con Django Rest Framework
* Deploy en la nube (Render / AWS)

---

## 👨‍💻 Autor

Desarrollado por **Sebastián Osorio**

---

## 🎮 Vista previa del sistema

Sistema enfocado en una experiencia tipo gaming store con:

* Interfaz moderna
* Interacciones fluidas
* Feedback visual constante

---

## ✅ Estado del proyecto

✔ Funcional
✔ Estable
✔ Listo para entrega académica

---
