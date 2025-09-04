import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Sidebar: carga de archivo
st.sidebar.header("📂 Cargar archivo de riesgos")
archivo = st.sidebar.file_uploader("Selecciona un archivo CSV", type=["csv"])

# Validación y carga de datos
if archivo is not None:
    try:
        df = pd.read_csv(archivo)
        columnas_requeridas = {'nombre_riesgo', 'probabilidad', 'impacto', 'categoria', 'tipo'}
        if columnas_requeridas.issubset(df.columns):
            st.success("✅ Archivo cargado correctamente")
            st.write("📋 Vista previa de riesgos cargados:")
            st.dataframe(df)
        else:
            st.error("❌ El archivo debe contener las columnas: nombre_riesgo, probabilidad, impacto, categoria, tipo")
            st.stop()
    except Exception as e:
        st.error(f"❌ Error al leer el archivo: {e}")
        st.stop()
else:
    st.info("ℹ️ Usando datos de ejemplo precargados")
    df = pd.DataFrame({
        'nombre_riesgo': ['Falla técnica', 'Demora logística', 'Oportunidad de mejora'],
        'probabilidad': [0.3, 0.5, 0.2],
        'impacto': [5, 8, -3],
        'categoria': ['Técnico', 'Operativo', 'Mejora'],
        'tipo': ['Negativo', 'Negativo', 'Positivo']
    })

# Función de simulación
def simular_riesgos(df, iteraciones=10000):
    resultados = []
    for _ in range(iteraciones):
        impacto = 0
        for _, r in df.iterrows():
            if np.random.rand() < r['probabilidad']:
                impacto += r['impacto']
        resultados.append(impacto)
    return resultados

# Interfaz principal
st.title("🎯 Simulador de Riesgos con Monte Carlo")
st.write("📋 Riesgos simulados:")
st.dataframe(df)

# Validación de columnas antes de simular
if 'probabilidad' not in df.columns or 'impacto' not in df.columns:
    st.error("❌ Las columnas 'probabilidad' e 'impacto' son necesarias para simular.")
    st.stop()

# Simulación
iteraciones = st.slider("Número de simulaciones", 1000, 20000, 10000)
resultados = simular_riesgos(df, iteraciones)

import datetime
fecha = datetime.datetime.now().strftime("%Y%m%d_%H%M")

# Histograma simple
st.subheader("📈 Distribución de impacto total")
fig, ax = plt.subplots()
ax.hist(resultados, bins=50, color='skyblue')
fig.savefig(f"histograma_{fecha}_{iteraciones}sim.png")  # ← Guarda el gráfico
st.pyplot(fig)

# Percentiles
st.write("🔍 Percentiles clave:")
st.write(f"P50: {np.percentile(resultados, 50):.2f}")
st.write(f"P80: {np.percentile(resultados, 80):.2f}")
st.write(f"P95: {np.percentile(resultados, 95):.2f}")

# Exportación de resultados
st.subheader("📤 Exportar resultados")

# Convertir resultados a DataFrame
df_resultados = pd.DataFrame({'Impacto_total': resultados})

# Botón para descargar CSV
st.download_button(
    label="📥 Descargar simulación en CSV",
    data=df_resultados.to_csv(index=False).encode('utf-8'),
    file_name='resultados_simulacion.csv',
    mime='text/csv'
)

# Exportar percentiles como texto
percentiles_texto = f"""P50: {np.percentile(resultados, 50):.2f}
P80: {np.percentile(resultados, 80):.2f}
P95: {np.percentile(resultados, 95):.2f}
"""

st.download_button(
    label="📥 Descargar percentiles",
    data=percentiles_texto.encode('utf-8'),
    file_name='percentiles.txt',
    mime='text/plain'
)

# KDE con Seaborn
st.subheader("📊 Distribución con KDE (Seaborn)")
fig2, ax2 = plt.subplots()
sns.histplot(resultados, kde=True, color='skyblue', ax=ax2)
ax2.axvline(np.percentile(resultados, 50), color='green', linestyle='--', label='P50')
ax2.axvline(np.percentile(resultados, 80), color='orange', linestyle='--', label='P80')
ax2.axvline(np.percentile(resultados, 95), color='red', linestyle='--', label='P95')
ax2.legend()
fig2.savefig(f"kde_{fecha}_{iteraciones}sim.png")  # ← Guarda el gráfico
st.pyplot(fig2)

# Agrupación por categoría
if 'categoria' in df.columns and 'tipo' in df.columns:
    st.subheader("📂 Riesgos agrupados por categoría")
    categorias = df['categoria'].unique()
    for cat in categorias:
        subset = df[df['categoria'] == cat]
        st.write(f"🔸 **{cat}** ({len(subset)} riesgos)")
        st.dataframe(subset[['nombre_riesgo', 'probabilidad', 'impacto', 'tipo']])

    # Conteo por categoría
    st.subheader("📊 Número de riesgos por categoría")
    conteo = df['categoria'].value_counts()
    fig_cat, ax_cat = plt.subplots()
    ax_cat.bar(conteo.index, conteo.values, color='salmon')
    ax_cat.set_ylabel("Cantidad de riesgos")
    ax_cat.set_xlabel("Categoría")
    ax_cat.set_title("Distribución de riesgos por categoría")
    plt.xticks(rotation=45)
    st.pyplot(fig_cat)
else:
    st.warning("⚠️ Las columnas 'categoria' y 'tipo' son necesarias para agrupar riesgos.")
