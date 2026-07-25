import streamlit as st
import pandas as pd

st.set_page_config(page_title="Finanças", page_icon = ":moneybag:")

st.markdown("""
# Boas vindas!

## Nosso app financeiro!

Espero que você curta a experiência da nossa solução para organização financeira.

""")

#widget de upload de dados
file_upload = st.file_uploader(label="Faça upload dos dados aqui", type= "csv")

#verifica se algum arquivo foi feito upload
if file_upload:
    #leitura dos dados
    df = pd.read_csv(file_upload)
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date

    #exibicao dos dados se os indices
    exp1 = st.expander("Dados Brutos")
    columns_fmt = {"Valor":st.column_config.NumberColumn("Valor", format="R$ %f")} 
    exp1.dataframe(df, hide_index=True, column_config=columns_fmt)

    #Visao por instituição
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")

    #abas para diferentes visualizações
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Distribuição"])

    #exibe dataframe
    with tab_data:
        st.dataframe(df_instituicao)

    #exibe historico
    with tab_history:
        st.line_chart(df_instituicao)

    #exibe distribuição
    with tab_share:

        #filtro de data
        date = st.selectbox("Filtro Data", options=df_instituicao.index)

        #uma forma de imputar um filtro de data para selecionar os intervalos
        #date = st.date_input("Data para Distribuição", 
                    #min_value=df_instituicao.index.min(),
                    #max_value=df_instituicao.index.max())

        #if date not in df_instituicao.index():
        #    st.warning("Entre com uma data válida!")

        #else:
        
        #gráfico de distribuição
        st.bar_chart(df_instituicao.loc[date])
    
  

    
