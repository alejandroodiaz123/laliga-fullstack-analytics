import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuración de página
st.set_page_config(page_title="LaLiga Analytics", page_icon="⚽", layout="wide")

# Cargar datos
@st.cache_data
def cargar_datos():
    return pd.read_csv('matches_laliga_clean.csv')

df = cargar_datos()

# Título
st.title("⚽ Dashboard Analítico de LaLiga")
st.markdown("**Análisis de datos históricos de fútbol español**")

# Sidebar con filtros
st.sidebar.header("Filtros")
temporadas = sorted(df['season'].unique())
temporada_sel = st.sidebar.multiselect("Temporada", temporadas, default=temporadas[-1:])
equipos = sorted(df['team'].unique())
equipo_sel = st.sidebar.multiselect("Equipo", equipos, default=equipos[:5])

# Filtrar datos
df_filtrado = df[df['season'].isin(temporada_sel) if temporada_sel else df['season'].notna()]
if equipo_sel:
    df_filtrado = df_filtrado[df_filtrado['team'].isin(equipo_sel)]

# KPIs principales
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Partidos", len(df_filtrado))
with col2:
    st.metric("Goles Totales", int(df_filtrado['gf'].sum()))
with col3:
    victorias_local = len(df_filtrado[(df_filtrado['venue']=='Home') & (df_filtrado['result']=='W')])
    st.metric("Victorias Local", victorias_local)
with col4:
    avg_goles = df_filtrado['gf'].mean()
    st.metric("Promedio Goles", f"{avg_goles:.2f}")

st.markdown("---")

# GRÁFICO 1: Ventaja de local vs visitante
st.subheader("📊 1. Ventaja de Local vs Visitante")

resultados_venue = df_filtrado.groupby(['venue', 'result']).size().reset_index(name='count')
fig1 = px.bar(resultados_venue, x='venue', y='count', color='result',
              title='Distribución de Resultados por Localía',
              labels={'venue': 'Localía', 'count': 'Cantidad', 'result': 'Resultado'},
              color_discrete_map={'W': '#2ecc71', 'D': '#f39c12', 'L': '#e74c3c'})
st.plotly_chart(fig1, use_container_width=True)

# GRÁFICO 2: Top goleadores (eficiencia xG vs goles reales)
st.subheader("⚽ 2. Eficiencia Ofensiva por Equipo")

eficiencia = df_filtrado.groupby('team').agg({
    'gf': 'sum',
    'xg': 'sum',
    'ga': 'sum'
}).reset_index()
eficiencia['eficiencia'] = (eficiencia['gf'] / eficiencia['xg']).round(2)
eficiencia = eficiencia.sort_values('gf', ascending=False).head(10)

fig2 = go.Figure()
fig2.add_trace(go.Bar(x=eficiencia['team'], y=eficiencia['gf'], name='Goles Reales', marker_color='#3498db'))
fig2.add_trace(go.Bar(x=eficiencia['team'], y=eficiencia['xg'], name='xG Esperados', marker_color='#95a5a6'))
fig2.update_layout(title='Top 10 Equipos: Goles vs Expected Goals (xG)',
                   xaxis_title='Equipo', yaxis_title='Goles', barmode='group')
st.plotly_chart(fig2, use_container_width=True)

# Tabla de datos
st.subheader("📋 Datos Detallados")
st.dataframe(df_filtrado[['date', 'team', 'opponent', 'venue', 'result', 'gf', 'ga', 'xg', 'xga']].head(50))

# Footer
st.markdown("---")
st.caption("💡 Proyecto de Portfolio - Análisis de Datos con Python, Pandas y Streamlit")
