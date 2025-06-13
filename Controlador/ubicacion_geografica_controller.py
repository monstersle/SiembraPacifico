import folium 

latitud = 4.5610461
longitud = -74.1111772
altitud = 2643.500244140625   # metros
precision = 37.416   # metros de radio


# Crear un mapa centrado en la ubicación
mapa = folium.Map(location=[latitud, longitud], zoom_start=16)

# Añadir un marcador en la ubicación
folium.Marker(
    [latitud, longitud],
    popup=f"Lat: {latitud}, Lon: {longitud}, Alt: {altitud} m",
    tooltip="Ubicación exacta"
).add_to(mapa)

# Dibujar un círculo de precisión
folium.Circle(
    location=[latitud, longitud],
    radius=precision,  # en metros
    color="blue",
    fill=True,
    fill_opacity=0.2,
    popup=f"Precisión: {precision} m"
).add_to(mapa)

# Mostrar el mapa en un archivo HTML
mapa.save("ubicacion_con_precision.html")