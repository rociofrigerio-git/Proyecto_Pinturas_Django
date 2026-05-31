from django.shortcuts import render
from pinturas.models import Usuario, Estilo, Pintura, Historial
from datetime import datetime

#--------------------------------------------------------------------------------------------------------





def mostrarIndex(request):
    return render(request, 'index.html')





#--------------------------------------------------------------------------------------------------------





def iniciarSesion(request):
    if request.method == "POST":
        nom = request.POST["txtusu"]
        pas = request.POST["txtpas"]

        comprobarLogin = Usuario.objects.filter(nombre_usuario=nom, password_usuario=pas).values()

        if comprobarLogin:
            request.session["estadoSesion"] = True
            request.session["idUsuario"] = comprobarLogin[0]['id']
            request.session["nomUsuario"] = nom.upper()

            datos = { 'nomUsuario' : nom.upper() }


            # Se registra en la tabla historial.
            descripcion = "Inicia Sesión"
            tabla = ""
            fechayhora = datetime.now()
            usuario = request.session["idUsuario"]
            his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
            his.save()


            if nom.upper() == "ADMIN":
                return render(request, 'menu_admin.html', datos)
            else:
                return render(request, 'menu_usuario.html', datos)
        
        else:
            datos = { 'r2' : 'Error De Usuario y/o Contraseña!!' }
            return render(request, 'index.html', datos)
    else:
        datos = { 'r2' : 'No Se Puede Procesar La Solicitud!!' }
        return render(request, 'index.html', datos)





#--------------------------------------------------------------------------------------------------------





def cerrarSesion(request):
    try:

        # Se registra en la tabla historial.
        descripcion = "Cierra Sesión"
        tabla = ""
        fechayhora = datetime.now()
        usuario = request.session["idUsuario"]
        his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
        his.save()

        del request.session["estadoSesion"]
        del request.session["idUsuario"]
        del request.session["nomUsuario"]

        return render(request, 'index.html')
    except:
        return render(request, 'index.html')




#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------





def mostrarMenuAdmin(request):
    estadoSesion = request.session.get("estadoSesion")
    nomUsuario = request.session.get("nomUsuario")

    if estadoSesion is True:
        if nomUsuario.upper() == "ADMIN":
            datos = { 'nomUsuario' : nomUsuario }
            return render(request, 'menu_admin.html', datos)
        else:
            datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
            return render(request, 'index.html', datos)
    else:
        datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
        return render(request, 'index.html', datos)




#--------------------------------------------------------------------------------------------------------





def mostrarMenuUsuario(request):
    estadoSesion = request.session.get("estadoSesion")
    nomUsuario = request.session.get("nomUsuario")

    if estadoSesion is True:
        if nomUsuario.upper() != "ADMIN":
            datos = { 'nomUsuario' : nomUsuario }
            return render(request, 'menu_usuario.html', datos)
        else:
            datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
            return render(request, 'index.html', datos)
    else:
        datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
        return render(request, 'index.html', datos)





#--------------------------------------------------------------------------------------------------------





def mostrarFormRegistrarEstilo(request):
    estadoSesion = request.session.get("estadoSesion")
    nomUsuario = request.session.get("nomUsuario")

    if estadoSesion is True:
        if nomUsuario.upper() == "ADMIN":

            est = Estilo.objects.all().values().order_by("nombre_estilo")

            datos = { 'nomUsuario' : nomUsuario, 'est' : est }

            return render(request, 'form_registrar_estilos.html', datos)
        else:
            datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
            return render(request, 'index.html', datos)
    else:
        datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
        return render(request, 'index.html', datos)





#--------------------------------------------------------------------------------------------------------





def registrarEstilo(request):
    if request.method == "POST":
        nom = request.POST["txtest"].upper()

        comprobarEstilo = Estilo.objects.filter(nombre_estilo=nom)
        if comprobarEstilo:

            est = Estilo.objects.all().values().order_by("nombre_estilo")

            datos = { 
                'nomUsuario' : request.session["nomUsuario"],
                'est' : est,
                'r2' : 'El Estilo ('+str(nom.upper())+') Ya Existe!!' 
            }
            return render(request, 'form_registrar_estilos.html', datos)    

        else:

            est = Estilo(nombre_estilo=nom)
            est.save()


            # Se registra en la tabla historial.
            descripcion = "Insert realizado ("+str(nom.lower())+")"
            tabla = "Estilo"
            fechayhora = datetime.now()
            usuario = request.session["idUsuario"]
            his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
            his.save()


            est = Estilo.objects.all().values().order_by("nombre_estilo")
            datos = {
                'nomUsuario' : request.session["nomUsuario"], 
                'est' : est, 
                'r' : 'Estilo ('+str(nom.upper())+' Registrado Correctamente!!)!!'
            }
            return render(request, 'form_registrar_estilos.html', datos)

    else:
        est = Estilo.objects.all().values().order_by("nombre_estilo")
        datos = {
            'nomUsuario' : request.session["nomUsuario"], 
            'est' : est, 
            'r2' : 'Debe Presionar El Boton Para Registrar Un Estilo!!'
        }
        return render(request, 'form_registrar_estilos.html', datos)





#--------------------------------------------------------------------------------------------------------





def mostrarFormActualizarEstilo(request, id):
    try:
        
        estadoSesion = request.session.get("estadoSesion")
        if estadoSesion is True:
            nomUsuario = request.session.get("nomUsuario")
            if nomUsuario == "ADMIN":
                
                encontrado = Estilo.objects.get(id=id)
                est = Estilo.objects.all().values().order_by("nombre_estilo")
                datos = {
                    'nomUsuario' : request.session["nomUsuario"],
                    'encontrado' : encontrado,
                    'est' : est,                    
                }
                return render(request, 'form_actualizar_estilos.html', datos)


            else:
                est = Estilo.objects.all().values().order_by("nombre_estilo")
                datos = {
                    'nomUsuario' : request.session["nomUsuario"],
                    'est' : est,
                    'r2' : 'No Tiene Los Permisos Para Realizar La Acción!!'
                }
                return render(request, 'form_registrar_estilos.html', datos)
        
        else:

            est = Estilo.objects.all().values().order_by("nombre_estilo")
            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'est' : est,
                'r2' : 'Debe Iniciar Sesión Para Acceder!!'
            }
            return render(request, 'index.html', datos)

    except:
        est = Estilo.objects.all().values().order_by("nombre_estilo")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'est' : est,
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Actualizar!!'
        }

        return render(request, 'form_registrar_estilos.html', datos)





#--------------------------------------------------------------------------------------------------------





def actualizarEstilo(request, id):
    try:
        nom = request.POST["txtest"]

        est = Estilo.objects.get(id=id)
        est.nombre_estilo = nom.upper()
        est.save()

        # Se registra en la tabla historial.
        descripcion = "Actualización realizada ("+str(nom.lower())+")"
        tabla = "Estilo"
        fechayhora = datetime.now()
        usuario = request.session["idUsuario"]
        his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
        his.save()

        est = Estilo.objects.all().values().order_by("nombre_estilo")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'est' : est,
            'r' : 'Datos Modificados Correctamente!!'
        }

        return render(request, 'form_registrar_estilos.html', datos)

    except:
        est = Estilo.objects.all().values().order_by("nombre_estilo")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'est' : est,
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Actualizar!!'
        }

        return render(request, 'form_registrar_estilos.html', datos)





#--------------------------------------------------------------------------------------------------------





def eliminarEstilo(request, id):
    try:
        est = Estilo.objects.get(id=id)
        nom = est.nombre_estilo
        est.delete()

        # Se registra en la tabla historial.
        descripcion = "Eliminación realizada ("+str(nom.lower())+")"
        tabla = "Estilo"
        fechayhora = datetime.now()
        usuario = request.session["idUsuario"]
        his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
        his.save()

        est = Estilo.objects.all().values().order_by("nombre_estilo")
        datos = {
            'nomUsuario' : request.session["nomUsuario"], 
            'est' : est, 
            'r' : 'Registro ('+str(nom.upper())+') Eliminado Correctamente!!!!'
        }
        return render(request, 'form_registrar_estilos.html', datos)

    except:

        est = Estilo.objects.all().values().order_by("nombre_estilo")
        datos = {
            'nomUsuario' : request.session["nomUsuario"], 
            'est' : est, 
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Eliminar!!'
        }
        return render(request, 'form_registrar_estilos.html', datos)





#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------





def mostrarListarHistorial(request):
    try:
        estadoSesion = request.session.get("estadoSesion")
        if estadoSesion is True:
            if request.session["nomUsuario"].upper() == "ADMIN":
                his = Historial.objects.select_related("usuario").all().order_by("-fecha_hora_historial")
                datos = {
                    'nomUsuario' : request.session["nomUsuario"],
                    'his' : his
                }
                return render(request, 'listar_historial.html', datos)

            else:
                datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
                return render(request, 'index.html', datos)

        else:
            datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
            return render(request, 'index.html', datos)

    except:
        datos = { 'r2' : 'Error Al Obtener Historial!!' }
        return render(request, 'index.html', datos)





#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------





def mostrarListarPinturas(request):
    estadoSesion = request.session.get("estadoSesion")
    if estadoSesion is True:
        if request.session["nomUsuario"] != "ADMIN":
            pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")

            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'pin' : pin
            }

            return render(request, 'listar_pinturas.html', datos)
        
        else:
            datos = { 
                'r2' : 'No Tiene Los Permisos Suficientes Para Acceder!!',
            }
            return render(request, 'index.html', datos)
    else:
        datos = { 
            'r2' : 'Debe Iniciar Sesión Para Acceder!!',
        }
        return render(request, 'index.html', datos)





#--------------------------------------------------------------------------------------------------------





def eliminarPintura(request, id):
    try:
        pin = Pintura.objects.get(id=id)
        tit = pin.titulo_pintura
        pin.delete()

        # Se registra en la tabla historial.
        descripcion = "Eliminación realizada ("+str(tit.lower())+")"
        tabla = "Pintura"
        fechayhora = datetime.now()
        usuario = request.session["idUsuario"]
        his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
        his.save()

        pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'pin' : pin,
            'r' : 'Registro de Pintura ('+str(tit)+') Eliminado Correctamente!!'
        }

        return render(request, 'listar_pinturas.html', datos)

    except:
        pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'pin' : pin,
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Eliminar!!'
        }

        return render(request, 'listar_pinturas.html', datos)





#--------------------------------------------------------------------------------------------------------





def mostrarFormRegistrarPinturas(request):
    estadoSesion = request.session.get("estadoSesion")
    if estadoSesion is True:
        if request.session["nomUsuario"].upper() != "ADMIN":
            opcionesEstilos = Estilo.objects.all().values().order_by("nombre_estilo")
            datos = { 
                'nomUsuario' : request.session["nomUsuario"],
                'opcionesEstilos' : opcionesEstilos
            }
            return render(request, 'form_registrar_pinturas.html', datos)
        else:
            datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
            return render(request, 'index.html', datos)
    else:
        datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
        return render(request, 'index.html', datos)






#--------------------------------------------------------------------------------------------------------





def registrarPintura(request):
    if request.method == "POST":
        tit = request.POST["txttit"].upper()
        est = request.POST["cboest"]
        pre = request.POST["txtpre"]

        comprobarTitulo = Pintura.objects.filter(titulo_pintura=tit)
        if comprobarTitulo:
            opcionesEstilos = Estilo.objects.all().values().order_by("nombre_estilo")
            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'opcionesEstilos' : opcionesEstilos,
                'r2' : 'El Titulo De Pintura ('+str(tit)+') ya Existe!!'
            }
            return render(request, 'form_registrar_pinturas.html', datos)

        else:
            
            pin = Pintura(titulo_pintura=tit, precio_pintura=pre, estilo_id=est)
            pin.save()

            # Se registra en la tabla historial.
            descripcion = "Insert realizado ("+str(tit.lower())+")"
            tabla = "Pintura"
            fechayhora = datetime.now()
            usuario = request.session["idUsuario"]
            his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
            his.save()

            opcionesEstilos = Estilo.objects.all().values().order_by("nombre_estilo")
            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'opcionesEstilos' : opcionesEstilos,
                'r' : 'Pintura ('+str(tit)+') Registrada Correctamente!!'
            }
            return render(request, 'form_registrar_pinturas.html', datos)

    else:
        opcionesEstilos = Estilo.objects.all().values().order_by("nombre_estilo")
        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'opcionesEstilos' : opcionesEstilos,
            'r2' : 'Debe Presionar El Botón Para Registrar Pinturas!!'
        }
        return render(request, 'form_registrar_pinturas.html', datos)





#--------------------------------------------------------------------------------------------------------





def mostrarFormActualizarPintura(request, id):
    try:
        estadoSesion = request.session.get("estadoSesion")
        if estadoSesion is True:
            if request.session["nomUsuario"] != "ADMIN":
                encontrado = Pintura.objects.get(id=id)
                opcionesEstilos = Estilo.objects.all().values().order_by("nombre_estilo")
                datos = { 
                    'nomUsuario' : request.session["nomUsuario"],
                    'encontrado' : encontrado,
                    'opcionesEstilos' : opcionesEstilos
                }
                return render(request, 'form_actualizar_pinturas.html', datos)

            else:
                datos = { 'r2' : 'No Tiene Permisos Suficientes Para Acceder!!' }
                return render(request, 'index.html', datos)

        else:
            datos = { 'r2' : 'Debe Iniciar Sesión Para Acceder!!' }
            return render(request, 'index.html', datos)

    except:
        pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")

        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'pin' : pin,
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Mostrar Datos!!'
        }

        return render(request, 'listar_pinturas.html', datos)





#--------------------------------------------------------------------------------------------------------





def actualizarPintura(request, id):
    try:
        if request.method == "POST":
            tit = request.POST["txttit"].upper()
            est = request.POST["cboest"]
            pre = request.POST["txtpre"]

            pin = Pintura.objects.get(id=id)
            pin.titulo_pintura = tit
            pin.estilo_id = est
            pin.precio_pintura = pre
            pin.save()

            # Se registra en la tabla historial.
            descripcion = "Actualización realizada ("+str(tit.lower())+")"
            tabla = "Pintura"
            fechayhora = datetime.now()
            usuario = request.session["idUsuario"]
            his = Historial(descripcion_historial=descripcion, tabla_afectada_historial=tabla, fecha_hora_historial=fechayhora, usuario_id=usuario)
            his.save()

            pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")
            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'pin' : pin,
                'r' : 'Datos De Pintura ('+str(id)+') Modificados Correctamente!!'
            }
            return render(request, 'listar_pinturas.html', datos)

        else:
            pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")
            datos = {
                'nomUsuario' : request.session["nomUsuario"],
                'pin' : pin,
                'r2' : 'El ID ('+str(id)+') No Existe. Imposible Mostrar Datos!!'
            }
            return render(request, 'listar_pinturas.html', datos)

    except:
        pin = Pintura.objects.select_related("estilo").all().order_by("titulo_pintura")
        datos = {
            'nomUsuario' : request.session["nomUsuario"],
            'pin' : pin,
            'r2' : 'El ID ('+str(id)+') No Existe. Imposible Actualizar!!'
        }
        return render(request, 'listar_pinturas.html', datos)





#--------------------------------------------------------------------------------------------------------
