import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.header("📂 Cargar archivo de riesgos")
archivo = st.sidebar.file_uploader("Selecciona un archivo CSV", type=["csv"])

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
    st.info("ℹ️ Usa el archivo de ejemplo precargado")
    df = pd.DataFrame({
        'nombre_riesgo': ['Falla técnica', 'Demora logística', 'Oportunidad de mejora'],
        'probabilidad': [0.3, 0.5, 0.2],
        'impacto': [5, 8, -3],
        'categoria': ['Técnico', 'Operativo', 'Mejora'],
        'tipo': ['Negativo', 'Negativo', 'Positivo']
    })

# Funciones de simulación
def simular_riesgos(df, iteraciones=10000):
    resultados = []
    for _ in range(iteraciones):
        impacto = 0
        for _, r in df.iterrows():
            if np.random.rand() < r['probabilidad']:
                impacto += r['impacto']
        resultados.append(impacto)
    return resultados

# Datos simulados
df = pd.DataFrame({
    'nombre_riesgo': ['Falla técnica', 'Demora logística', 'Oportunidad de mejora'],
    'probabilidad': [0.3, 0.5, 0.2],
    'impacto': [5, 8, -3],
    'categoria': ['Técnico', 'Operativo', 'Mejora'],
    'tipo': ['Negativo', 'Negativo', 'Positivo']
})

# Interfaz Streamlit
st.title("🎯 Simulador de Riesgos con Monte Carlo")
st.write("📋 Riesgos simulados:", df)
iteraciones = st.slider("Número de simulaciones", 1000, 20000, 10000)
resultados = simular_riesgos(df, iteraciones)

st.subheader("📈 Distribución de impacto total")
fig, ax = plt.subplots()
ax.hist(resultados, bins=50, color='skyblue')
st.pyplot(fig)

st.write("🔍 Percentiles clave:")
st.write(f"P50: {np.percentile(resultados, 50):.2f}")
st.write(f"P80: {np.percentile(resultados, 80):.2f}")
st.write(f"P95: {np.percentile(resultados, 95):.2f}")

st.subheader("📊 Distribución con KDE (Seaborn)")
fig2, ax2 = plt.subplots()
sns.histplot(resultados, kde=True, color='skyblue', ax=ax2)
ax2.axvline(np.percentile(resultados, 50), color='green', linestyle='--', label='P50')
ax2.axvline(np.percentile(resultados, 80), color='orange', linestyle='--', label='P80')
ax2.axvline(np.percentile(resultados, 95), color='red', linestyle='--', label='P95')
ax2.legend()
st.pyplot(fig2)

st.subheader("📂 Riesgos agrupados por categoría")
categorias = df['categoria'].unique()
for cat in categorias:
    subset = df[df['categoria'] == cat]
    st.write(f"🔸 **{cat}** ({len(subset)} riesgos)")
    st.dataframe(subset[['nombre_riesgo', 'probabilidad', 'impacto', 'tipo']])

st.subheader("📊 Número de riesgos por categoría")
conteo = df['categoria'].value_counts()
fig_cat, ax_cat = plt.subplots()
ax_cat.bar(conteo.index, conteo.values, color='salmon')
ax_cat.set_ylabel("Cantidad de riesgos")
ax_cat.set_xlabel("Categoría")
ax_cat.set_title("Distribución de riesgos por categoría")
plt.xticks(rotation=45)
st.pyplot(fig_cat)
