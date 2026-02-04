import streamlit as st 
import pandas as pd

st.set_page_config(page_title="Dashboard de Ventas de Chocolate", layout="wide")

st.title("Dashboard de Ventas de Chocolate")
st.markdown("Analisis de ventas por pais, vendedor y producto.")

@st.cache_data
def load_data():
    df = pd.read_csv('Chocolate Sales.csv')
    df['Amount'] = df['Amount'].str.replace('$', '').str.replace(',', '').astype(float)
    df['Date'] = pd.to_datetime(df['Date'], dayfirst = True)
    return df

df = load_data()

st.sidebar.header("Filtros")

paises = df['Country'].unique()
pais_seleccionado = st.sidebar.multiselect("Seleccione un país: ", paises, default=paises)

vendedores = df['Sales Person'].unique()
vendedor_seleccionado = st.sidebar.multiselect("Seleccione un vendedor: ", vendedores, default = vendedores)

df_filtrado = df[df['Country'].isin(pais_seleccionado) & df['Sales Person'].isin(vendedor_seleccionado)]

col1, col2 = st.columns(2)

total_ventas = df_filtrado['Amount'].sum()
col1.metric("Ventas totales", 2)

promedio_venta = df_filtrado['Amount'].mean()
col2.metric("Venta promedio", 2)

st.divider()

izq, der = st.columns(2)

with izq:
    st.subheader("Ventas por Productos")
    ventas_producto = df_filtrado.groupby('Product')['Amount'].sum().sort_values(ascending = True)
    st.bar_chart(ventas_producto)

with der: 
    st.subheader("Top Vendedores")
    cajas_por_vendedor = df_filtrado.groupby('Sales Person')['Boxes Shipped'].sum().sort_values(ascending = False).head(10)
    st.bar_chart(cajas_por_vendedor)

st.dataframe(df_filtrado)

