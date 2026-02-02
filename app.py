import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard de Salários na Área de Dados",
    page_icon="📊",
    layout="wide",
)

#carregamento dados
df = pd.read_csv("https://raw.githubusercontent.com/vqrca/dashboard_salarios_dados/refs/heads/main/dados-imersao-final.csv")

#sidebar
st.sidebar.header("🔍 Filtros")

#filtro anos
anos_disponiveis = sorted(df['ano'].unique())
anos_selecionados = st.sidebar.multiselect("Ano", anos_disponiveis,default=anos_disponiveis)

#filtro senioridade
senioridades_disponiveis = sorted(df['senioridade'].unique())
senioridades_selecionadas = st.sidebar.multiselect("Senioridade", senioridades_disponiveis, default=senioridades_disponiveis)

#filtro contratos
contratos_disponiveis = sorted(df['contrato'].unique())
contratos_selecionados = st.sidebar.multiselect("Tipo de Contrato", contratos_disponiveis, default=contratos_disponiveis)

#filtro tamanho empresa
tamanhos_disponiveis = sorted(df['tamanho_empresa'].unique())
tamanhos_selecionados = st.sidebar.multiselect("Tamanho da Empresa", tamanhos_disponiveis, default=tamanhos_disponiveis)

#filtragem dataframe
df_filtrado = df[
    (df['ano'].isin(anos_selecionados)) &
    (df['senioridade'].isin(senioridades_selecionadas)) &
    (df['contrato'].isin(contratos_selecionados)) &
    (df['tamanho_empresa'].isin(tamanhos_selecionados))
]

#conteúdo
st.title("🎲 Dashboard de Análise de Salários na Área de Dados")
st.markdown("Explore os dados salariais na área de dados nos últimos anos. Utilizes os filtros à esquerdad para refinar sua análise.")

#métricas principais
st.subheader("Métricas gerais (Salário anual em USD)")

if not df_filtrado.empty:
    salario_medio = df_filtrado['usd'].mean()
    salario_maximo = df_filtrado['usd'].max()
    total_registros = df_filtrado.shape[0]
    cargo_mais_frequente = df_filtrado["cargo"].mode()[0]
else:
    salario_medio, salario_maximo, total_registros, cargo_mais_frequente = 0, 0, 0, ""
col1, col2, col3, col4 = st.columns(4)
col1.metric("Salário médio", f"${salario_medio:,.0f}")
col2.metric("Salário máximo", f"${salario_maximo:,.0f}")
col3.metric("Total de registros", f"{total_registros:,}")
col4.metric("Cargo mais frequente", cargo_mais_frequente)

st.markdown("---")

# Gráficos
if not df_filtrado.empty:
    col1, col2 = st.columns(2)
    
    with col1:
        fig_salario_senioridade = px.box(df_filtrado, x='senioridade', y='usd', title='Distribuição de Salários por Senioridade')
        st.plotly_chart(fig_salario_senioridade, use_container_width=True)
    
    with col2:
        fig_salario_contrato = px.bar(df_filtrado.groupby('contrato')['usd'].mean().reset_index(), x='contrato', y='usd', title='Salário Médio por Tipo de Contrato')
        st.plotly_chart(fig_salario_contrato, use_container_width=True)
    
    st.markdown("---")
    st.subheader("Análise detalhada")
    st.dataframe(df_filtrado, use_container_width=True)
else:
    st.warning("Nenhum dado encontrado com os filtros selecionados.")

