from flask import Flask, render_template, jsonify, send_file,Response
import io
import base64
import networkx as nx
import matplotlib
matplotlib.use('Agg')  # Backend sin GUI
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import heapq
import random
app = Flask(__name__)

dia_actual = 0
#-------------------------------------------------------Quicksort
Refugio_33={
    "Nuka-Cola (lote)":10,
    "Chips de agua":12,
    "Enlatados (lote)":20,
    "Servoarmaduras":5,
    "Kits de terraformacion":12,
    "Armas (Lote)":9
    }
Refugio_15={
    "Nuka-Cola (lote)":25,
    "Chips de agua":3,
    "Enlatados (lote)":3,
    "Servoarmaduras":6,
    "Kits de terraformacion":5,
    "Armas (Lote)":1
    }
Refugio_0={
    "Nuka-Cola (lote)":10,
    "Chips de agua":20,
    "Enlatados (lote)":20,
    "Servoarmaduras":7,
    "Kits de terraformacion":2,
    "Armas (Lote)":7
    }
Refugio_31={
    "Nuka-Cola (lote)":13,
    "Chips de agua":8,
    "Enlatados (lote)":20,
    "Servoarmaduras":1,
    "Kits de terraformacion":13,
    "Armas (Lote)":20
    }
Refugio_76={
    "Nuka-Cola (lote)":10,
    "Chips de agua":30,
    "Enlatados (lote)":1,
    "Servoarmaduras":3,
    "Kits de terraformacion":5,
    "Armas (Lote)":14
    }
Refugio_13={
    "Nuka-Cola (lote)":1,
    "Chips de agua":3,
    "Enlatados (lote)":23,
    "Servoarmaduras":20,
    "Kits de terraformacion":17,
    "Armas (Lote)":12
    }
Lista_transporte={
    "Nuka-Cola (lote)":0,
    "Chips de agua":0,
    "Enlatados (lote)":0,
    "Servoarmaduras":0,
    "Kits de terraformacion":0,
    "Armas (Lote)":0
}
#--------------------------------------------Reiniciar listas
inicio_Refugio_33=Refugio_33.copy()
inicio_Refugio_15=Refugio_15.copy()
inicio_Refugio_0=Refugio_0.copy()
inicio_Refugio_31=Refugio_31.copy()
inicio_Refugio_76=Refugio_76.copy()
inicio_Refugio_13=Refugio_13.copy()
inicio_Transporte=Lista_transporte.copy()
def reiniciar_listas():
   global Refugio_33,Refugio_15,Refugio_0,Refugio_31,Refugio_76,Refugio_13,Lista_transporte,dia_actual
   Refugio_33=inicio_Refugio_33.copy()
   Refugio_15=inicio_Refugio_15.copy()
   Refugio_0=inicio_Refugio_0.copy()
   Refugio_31=inicio_Refugio_31.copy()
   Refugio_76=inicio_Refugio_76.copy()
   Refugio_13=inicio_Refugio_13.copy()
   Lista_transporte=inicio_Transporte.copy()
   dia_actual=0
#Quicksort para diccionarios con Values() como referencia
def quicksort_ascendente(arr):

  if len(arr) <= 1:
    return arr

  else:
    pivote = arr[len(arr)//2][1]
    print('Pivote elegido',pivote)
    menores = [x for x in arr if x[1] < pivote]
    iguales = [x for x in arr if x[1] == pivote]
    mayores = [x for x in arr if x[1] > pivote]

    return quicksort_ascendente(menores) + iguales + quicksort_ascendente(mayores)

def quicksort_descenente(arr):

  if len(arr) <= 1:
    return arr

  else:
    pivote = arr[len(arr)//2][1]
    print('Pivote elegido',pivote)
    menores = [x for x in arr if x[1] < pivote]
    iguales = [x for x in arr if x[1] == pivote]
    mayores = [x for x in arr if x[1] > pivote]

    return  quicksort_descenente(mayores) + iguales + quicksort_descenente(menores)


#--------------------------------------------------------Dijkstra
# grafo original
Lista_ciudades = [33, 13, 15, 31, 0, 76]
grafo = nx.DiGraph()
grafo.add_nodes_from(Lista_ciudades)

# Aristas ( código original)
grafo.add_edge(33, 13, peso=3)
grafo.add_edge(33, 15, peso=4)
grafo.add_edge(33, 31, peso=9)
grafo.add_edge(33, 0, peso=8)
grafo.add_edge(33, 76, peso=5)
grafo.add_edge(13, 33, peso=3)
grafo.add_edge(13, 15, peso=7)
grafo.add_edge(13, 31, peso=9)
grafo.add_edge(13, 0, peso=2)
grafo.add_edge(13, 76, peso=3)
grafo.add_edge(15, 33, peso=4)
grafo.add_edge(15, 13, peso=7)
grafo.add_edge(15, 31, peso=5)
grafo.add_edge(15, 0, peso=10)
grafo.add_edge(15, 76, peso=4)
grafo.add_edge(31, 33, peso=9)
grafo.add_edge(31, 13, peso=9)
grafo.add_edge(31, 15, peso=5)
grafo.add_edge(31, 0, peso=1)
grafo.add_edge(31, 76, peso=5)
grafo.add_edge(0, 33, peso=8)
grafo.add_edge(0, 13, peso=2)
grafo.add_edge(0, 15, peso=10)
grafo.add_edge(0, 31, peso=1)
grafo.add_edge(0, 76, peso=4)
grafo.add_edge(76, 33, peso=5)
grafo.add_edge(76, 13, peso=3)
grafo.add_edge(76, 15, peso=4)
grafo.add_edge(76, 31, peso=5)
grafo.add_edge(76, 0, peso=4)

#-------------------------------------------------------Enviar recursos locales
def sumar_tablas_locales(elemento,cantidad):
    for i in Refugio_33:
        if i==elemento:
          if Refugio_33[i]>=cantidad:
            Refugio_33[i]=Refugio_33[i]-cantidad
            Lista_transporte[i]=Lista_transporte[i]+cantidad
            return Refugio_33, Lista_transporte

def restar_tablas_locales(elemento,cantidad):
    for i in Refugio_33:
        if i==elemento:
          if Lista_transporte[i]>=cantidad:
            Lista_transporte[i]=Lista_transporte[i]-cantidad
            Refugio_33[i]=Refugio_33[i]+cantidad
            return Refugio_33, Lista_transporte

#-------------------------------------------------------Dinamic
def recursos(dias):
  global dia_actual
  mensajes = []
  contador=0
  Lista_refugios = [
      (Refugio_33, "Refugio 33"),
      (Refugio_15, "Refugio 15"),
      (Refugio_0, "Refugio 0"),
      (Refugio_31, "Refugio 31"),
      (Refugio_76, "Refugio 76"),
      (Refugio_13, "Refugio 13")
  ]
  for i in range(dias):
      
      dia_actual=dia_actual+1
      lista_potenciales=[]
      nombre= None
      numero_refugio= random.randint(1,6)
      if numero_refugio == 1:
        numero_refugio=Refugio_33
        nombre="Refugio 33"
      elif numero_refugio == 2:
        numero_refugio=Refugio_15
        nombre="Refugio 15"
      elif numero_refugio == 3:
        numero_refugio=Refugio_0
        nombre="Refugio 0"
      elif numero_refugio == 4:
        numero_refugio=Refugio_31
        nombre="Refugio 31"
      elif numero_refugio == 5:
        numero_refugio=Refugio_76
        nombre="Refugio 76"
      elif numero_refugio == 6:
        numero_refugio=Refugio_13
        nombre="Refugio 13"

      numero_recurso= random.randint(1,6)
      if numero_recurso == 1:
        numero_recurso="Nuka-Cola (lote)"
      elif numero_recurso == 2:
        numero_recurso="Chips de agua"
      elif numero_recurso == 3:
        numero_recurso="Enlatados (lote)"
      elif numero_recurso == 4:
        numero_recurso="Servoarmaduras"
      elif numero_recurso == 5:
        numero_recurso="Kits de terraformacion"
      elif numero_recurso == 6:
        numero_recurso="Armas (Lote)"

      if numero_refugio[numero_recurso]>0:
        numero_refugio[numero_recurso]=numero_refugio[numero_recurso]-1
        mensajes.append(f"Día {dia_actual}: El {nombre} ha usado una unidad de {numero_recurso}")

      else:
          contador2=0
          for i in numero_refugio:
             if numero_refugio[i]==0:
                contador2=contador2+1

          if contador2==6:
             mensajes.append(f"Día {dia_actual}: El {nombre} ha caido")
          else:   
             mensajes.append(f"Día {dia_actual}: El {nombre} no tiene unidades de {numero_recurso}")

          for refugio, nombre_ref in Lista_refugios:
              cantidad = refugio.get(numero_recurso, 0)
              lista_potenciales.append( (nombre_ref, refugio, cantidad) )

          lista_potenciales = sorted(lista_potenciales, key=lambda x: x[2], reverse=True)

          nombre_donante, refugio_donante, cantidad_donante = lista_potenciales[0]#Desempaquetar

          if nombre_donante=="Refugio 33":

            for i in refugio_donante:
               if refugio_donante[i]==0:
                  contador=contador+1

            if contador ==6:
              mensajes.append(f"Día { dia_actual}: El {nombre_donante} ha caido")
              return mensajes, contador  
            elif contador >= 1:
              mensajes.append(f"Día { dia_actual}: El {nombre_donante} ha entrado en crisis")
              return mensajes, contador
            else:
              mensajes.append(f"Día { dia_actual}: Se recomienda al refugio 33 enviar suministros de {numero_recurso} al {nombre}")
          else:
            numero_refugio[numero_recurso]=numero_refugio[numero_recurso]+1

            refugio_donante[numero_recurso]= refugio_donante[numero_recurso]-1
            mensajes.append(f"Día { dia_actual}: {nombre_donante} ha enviado una unidad de {numero_recurso} al {nombre}")
  return mensajes,contador
# ------------------------------------------------------Dinamic       
#-------------------------------------------------------Pronostico de agotamiento en 30 dias para prediccion de posible crisis
def pronostico_agotamiento(simulaciones=100, dias_max=30):
    Lista_refugios = [
    (Refugio_33, "Refugio 33"),
    (Refugio_15, "Refugio 15"),
    (Refugio_0, "Refugio 0"),
    (Refugio_31, "Refugio 31"),
    (Refugio_76, "Refugio 76"),
    (Refugio_13, "Refugio 13")
    ]
    resultados = {}
    for inventario, nombre in Lista_refugios:
        peor_caso = dias_max
        for _ in range(simulaciones):
            inv = inventario.copy()
            dia_agotado = dias_max
            for dia in range(1, dias_max+1):
                recurso = random.choice(list(inv.keys()))
                if inv[recurso] > 0:
                    inv[recurso] -= 1
                else:
                    pass
                if min(inv.values()) == 0:
                    dia_agotado = dia
                    break
            peor_caso = dia_agotado #cuantos dias deben pasar para que se agote el recurso
        resultados[nombre] = peor_caso
    return resultados
#-------------------------------------------------------Pronostico de agotamiento
#-------------------------------------------------------Enviar recursos otros refugios
def transporte_vacio():
   contador=0
   for i in Lista_transporte:
      if Lista_transporte[i]==0:
         contador+=1
      else:
         continue 
   return contador
         
def modificar_tablas_destino(destino):
  if destino=="15":
    for i in Refugio_15:
      if Lista_transporte[i]>0:
        Refugio_15[i]=Refugio_15[i]+Lista_transporte[i]
        Lista_transporte[i]=0

  if destino=="0":
    for i in Refugio_0:
      if Lista_transporte[i]>0:
        Refugio_0[i]=Refugio_0[i]+Lista_transporte[i]
        Lista_transporte[i]=0

  if destino=="31":
    for i in Refugio_31:
      if Lista_transporte[i]>0:
        Refugio_31[i]=Refugio_31[i]+Lista_transporte[i]
        Lista_transporte[i]=0

  if destino=="76":
    for i in Refugio_76:
      if Lista_transporte[i]>0:
        Refugio_76[i]=Refugio_76[i]+Lista_transporte[i]
        Lista_transporte[i]=0

  if destino=="13":
    for i in Refugio_13:
      if Lista_transporte[i]>0:
        Refugio_13[i]=Refugio_13[i]+Lista_transporte[i]
        Lista_transporte[i]=0

def reconstruir_camino(predecesores, origen, destino):
    camino = []
    nodo = destino
    while nodo is not None:
        camino.insert(0, nodo)
        nodo = predecesores[nodo]
    if camino[0] == origen:
        return camino
    else:
        return []

def Dijkstra(grafo, nodo_origen, peso_attr='peso'):
    distancias = {n: float('inf') for n in grafo.nodes()}
    predecesores = {n: None for n in grafo.nodes()}
    distancias[nodo_origen] = 0
    cola = [(0, nodo_origen)]

    while cola:
        distancia_actual, nodo_actual = heapq.heappop(cola)
        if distancia_actual > distancias[nodo_actual]:
            continue

        for vecino in grafo.neighbors(nodo_actual):
            peso = grafo[nodo_actual][vecino].get(peso_attr, 1)
            nueva_distancia = distancias[nodo_actual] + peso

            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                predecesores[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_distancia, vecino))
    
    return distancias, predecesores

@app.route('/')
def inicio():
    reiniciar_listas()
    dia_actual = 0
    return render_template('index.html')

@app.route('/tabla_transporte/<destino>')
def tabla_transporte_destino(destino):
    contador = transporte_vacio()

    # Si está vacía, avisamos al frontend
    if contador == 6:
        return jsonify({
            "tablaTransporte": "",
            "mensaje": "La lista de transporte está vacía"
        })

    # Si no está vacía, actualizamos normalmente
    modificar_tablas_destino(destino)
    html_transporte = render_template('tabla_transporte.html', datos=Lista_transporte.items())

    return jsonify({
        "tablaTransporte": html_transporte,
        "mensaje": ""
    })


@app.route('/tabla_transporte/<elemento>/<int:cantidad>/<operacion>')
def tablas_modificadas(elemento, cantidad,operacion):
   if operacion=="-":
      restar_tablas_locales(elemento,cantidad)
   else:
      sumar_tablas_locales(elemento,cantidad)

   transporte = list(Lista_transporte.items())
   refugio = list(Refugio_33.items())

    # Renderizamos los fragmentos HTML de ambas tablas
   html_transporte = render_template('tabla_transporte.html', datos=transporte)
   html_refugio = render_template('tabla.html', datos=refugio)

    # Enviamos ambos como respuesta JSON
   return jsonify({
        'tablaTransporte': html_transporte,
        'tablaRefugio': html_refugio
   })

@app.route('/tabla_refugio/<orden>')
def tabla_refugio(orden):
    # Convertimos a lista de tuplas
    items = list(Refugio_33.items())
    # Aplicamos quicksort según el tipo de orden
    if orden == "asc":
        items = quicksort_ascendente(items)
    else:
        items = quicksort_descenente(items)
    # Devolvemos un HTML parcial (solo la tabla)
    return render_template('tabla.html', datos=items)


@app.route('/tabla_transporte')
def tabla_transporte():
    # Convertimos a lista de tuplas
    transporte = list(Lista_transporte.items())
    
    return render_template('tabla_transporte.html', datos=transporte)


@app.route('/calcular_ruta/<int:destino>')
def calcular_ruta(destino):
    """Calcula la ruta y devuelve datos + imagen en base64"""
    origen = 33
    
    # Ejecutar Dijkstra
    distancias, predecesores = Dijkstra(grafo, origen)
    camino = reconstruir_camino(predecesores, origen, destino)
    
    if not camino:
        return jsonify({'error': 'No se encontró camino'}), 404
    
    # Generar imagen
    posiciones = nx.spring_layout(grafo, seed=10)
    pesos = nx.get_edge_attributes(grafo, "peso")
    aristas_camino = [(camino[i], camino[i+1]) for i in range(len(camino)-1)]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Intentar cargar fondo
    try:
        img = mpimg.imread("static/images/pip_boy_wallpaper.png")
        ax.imshow(img, extent=[-1.1, 1.1, -1.1, 1.1], aspect='auto')
    except:
        ax.set_facecolor('#0a0a0a')
    
    # Dibujar grafo
    colores_aristas = []
    anchos_aristas = []
    for arista in grafo.edges():
        if arista in aristas_camino:
            colores_aristas.append("#ff0000")  # Rojo para camino
            anchos_aristas.append(3)
        else:
            colores_aristas.append("#00ff00")
            anchos_aristas.append(1)
    
    nx.draw(
        grafo, posiciones, with_labels=True,
        node_color="#00aa00", edge_color=colores_aristas,
        font_color="black", font_weight="bold", 
        node_size=1500, ax=ax, arrows=True, 
        arrowsize=20, width=anchos_aristas
    )
    
    nx.draw_networkx_edge_labels(
        grafo, posiciones, edge_labels=pesos,
        font_color="#00ff00", font_size=6,
        bbox=dict(facecolor="darkgreen", edgecolor="none", alpha=0.7),
        ax=ax
    )
    
    ax.set_title(f"Refugio {origen} → Refugio {destino} | Distancia: {distancias[destino]}", 
                 fontsize=12, fontweight="bold", color="green")
    fig.patch.set_facecolor('#0a0a0a')
    plt.axis("off")
    
    # Convertir a base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight', facecolor='#0a0a0a')
    buffer.seek(0)
    imagen_base64 = base64.b64encode(buffer.read()).decode()
    plt.close(fig)
    
    return jsonify({
        'origen': origen,
        'destino': destino,
        'distancia': distancias[destino],
        'camino': camino,
        'imagen': imagen_base64
    })

@app.route('/gasto_recursos/<int:dias>')
def gasto_recursos(dias):
    mensajes_agotamiento=[]
    mensajes,contador= recursos(dias)

    transporte = list(Lista_transporte.items())
    refugio = list(Refugio_33.items())

    html_transporte = render_template('tabla_transporte.html', datos=transporte)
    html_refugio = render_template('tabla.html', datos=refugio)

        # Calcular peor caso de agotamiento
    pronostico = pronostico_agotamiento(simulaciones=100, dias_max=30)

    for nombre, dias_list in pronostico.items():
        mensajes_agotamiento.append(f" El {nombre} se encuentra a {dias_list} dia/s de entrar en crisis")

    return jsonify({
        'tablaTransporte': html_transporte,
        'tablaRefugio': html_refugio,
        "mensajes":mensajes,
        "mensajes_agotamiento":mensajes_agotamiento,
        "contador":contador,
        "dia_actual": dia_actual
    })


if __name__ == '__main__':
    app.run(debug=True)