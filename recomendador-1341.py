
# ==========================================================
# CBTIS 128
# Alumna: VALERIA YARETZI LOPEZ MARTINEZ
# NC: 1341
# Ejercicio No. 36
# Agrupacion de dispositivos IoT en hogar inteligente
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from pathlib import Path

# Crear carpeta de resultados
CARPETA = Path("resultados")
CARPETA.mkdir(exist_ok=True)

# ==========================================================
# 1. DATOS ORIGINALES
# ==========================================================

datos_iot = {
    "Device_ID": [f"IOT-{i:03d}" for i in range(1, 13)],
    "Consumo_Watts": [2, 3, 1, 4, 1800, 2200, 2000, 2400, 120, 150, 110, 140],
    "Mensajes_MQTT_Hora": [60, 120, 30, 90, 10, 15, 12, 20, 3600, 4000, 3500, 4200],
    "Tipo_Dispositivo": [
        "Sensor Puerta", "Termómetro", "Foco LED",
        "Sensor Movimiento", "Aire Acondicionado",
        "Calentador", "Horno", "Aire Acondicionado",
        "Cámara IP", "Timbre Video", "Cámara IP",
        "Monitor Bebé"
    ]
}

df = pd.DataFrame(datos_iot)

print("\n========================================")
print("DATOS ORIGINALES DE DISPOSITIVOS IOT")
print("========================================")
print(df.to_string(index=False))

df.to_csv(CARPETA / "datos_originales_1341.csv", index=False)

# ==========================================================
# 2. PREPARACION DE LOS DATOS
# ==========================================================

X = df[["Consumo_Watts", "Mensajes_MQTT_Hora"]]

escalador = StandardScaler()
X_escalado = escalador.fit_transform(X)

# ==========================================================
# 3. APLICAR K-MEANS
# ==========================================================

modelo = KMeans(n_clusters=3, random_state=42, n_init=10)

df["Grupo"] = modelo.fit_predict(X_escalado)

print("\n========================================")
print("DISPOSITIVOS AGRUPADOS")
print("========================================")
print(df.to_string(index=False))

df.to_csv(CARPETA / "dispositivos_agrupados_1341.csv", index=False)

# ==========================================================
# 4. MOSTRAR LOS GRUPOS
# ==========================================================

print("\n========================================")
print("RESUMEN DE GRUPOS")
print("========================================")

for grupo in sorted(df["Grupo"].unique()):
    print(f"\nGRUPO {grupo}")
    print(df[df["Grupo"] == grupo][
        ["Device_ID", "Tipo_Dispositivo",
         "Consumo_Watts", "Mensajes_MQTT_Hora"]
    ].to_string(index=False))

# ==========================================================
# 5. GRAFICA DE AGRUPAMIENTO
# ==========================================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Consumo_Watts",
    y="Mensajes_MQTT_Hora",
    hue="Grupo",
    palette="viridis",
    s=120
)

for i in range(len(df)):
    plt.annotate(
        df["Device_ID"][i],
        (df["Consumo_Watts"][i],
         df["Mensajes_MQTT_Hora"][i]),
        fontsize=8
    )

plt.title("Agrupacion de dispositivos IoT - NC 1341")
plt.xlabel("Consumo electrico (Watts)")
plt.ylabel("Mensajes MQTT por hora")
plt.grid(True)
plt.tight_layout()

plt.savefig(CARPETA / "agrupacion_iot_1341.png")
plt.show()

# ==========================================================
# 6. GRAFICA DE CONSUMO ELECTRICO
# ==========================================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=df,
    x="Device_ID",
    y="Consumo_Watts",
    hue="Grupo",
    palette="viridis"
)

plt.title("Consumo electrico de dispositivos IoT - NC 1341")
plt.xlabel("Identificador del dispositivo")
plt.ylabel("Consumo en Watts")
plt.tight_layout()

plt.savefig(CARPETA / "consumo_iot_1341.png")
plt.show()

# ==========================================================
# 7. GRAFICA DE MENSAJES MQTT
# ==========================================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=df,
    x="Device_ID",
    y="Mensajes_MQTT_Hora",
    hue="Grupo",
    palette="magma"
)

plt.title("Mensajes MQTT por hora - NC 1341")
plt.xlabel("Identificador del dispositivo")
plt.ylabel("Mensajes por hora")
plt.tight_layout()

plt.savefig(CARPETA / "mensajes_mqtt_1341.png")
plt.show()

# ==========================================================
# 8. CONCLUSION
# ==========================================================

print("\n========================================")
print("CONCLUSION")
print("========================================")

print("""
Se aplico el algoritmo K-Means para agrupar
12 dispositivos IoT de un hogar inteligente.

Se utilizaron dos caracteristicas:
1. Consumo electrico en Watts.
2. Mensajes MQTT por hora.

Los grupos permiten identificar similitudes
en el consumo y la comunicacion de los dispositivos.
""")

print("\nActividad terminada correctamente.")
print("Revisa la carpeta resultados.")
