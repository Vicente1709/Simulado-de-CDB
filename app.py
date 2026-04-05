import streamlit as st

# Configuração da aba do navegador
st.set_page_config(page_title="Simulador CDB Pro", page_icon="📈")


def calcular_ir(lucro, meses):
    """Calcula o valor do imposto de acordo com o tempo de investimento"""
    dias = meses * 30
    if dias <= 180:
        aliquota = 0.225
    elif dias <= 360:
        aliquota = 0.20
    elif dias <= 720:
        aliquota = 0.175
    else:
        aliquota = 0.15

    imposto = lucro * aliquota
    return imposto, aliquota * 100


st.title("📈 Calculadora de Investimento CDB")
st.markdown("Simule seus ganhos mensais com as taxas atuais.")

# Entradas
col1, col2 = st.columns(2)
with col1:
    valor_inicial = st.sidebar.number_input("Investimento Inicial (R$)", min_value=0.0, value=1000.0)
    aporte_mensal = st.sidebar.number_input("Aporte Mensal (R$)", min_value=0.0, value=200.0)

with col2:
    taxa_anual = st.sidebar.number_input("Taxa CDI anual SELIC`(%)", min_value=0.0, value=12.15)
    anos = st.sidebar.number_input("Tempo (Anos)", min_value=1, value=5, step=1)

if st.sidebar.button("Calcular Rendimento"):
    meses = anos * 12
    taxa_mensal = (1 + (taxa_anual / 100)) ** (1 / 12) - 1

    total = valor_inicial
    total_investido = valor_inicial
    historico_valor = []
    historico_investido = []

    for _ in range(meses):
        total = total * (1 + taxa_mensal)
        total += aporte_mensal
        total_investido += aporte_mensal
        historico_valor.append(total)
        historico_investido.append(total_investido)

    dados_grafico = {
        "Total com Juros": historico_valor,
        "Total Investido": historico_investido
    }
    st.line_chart(dados_grafico)

    lucro_bruto = total - total_investido
    valor_ir, porcentagem_ir = calcular_ir(lucro_bruto, meses)
    total_liquido = total - valor_ir

    st.divider()
    k1, k2, k3 = st.columns(3)
    k1.metric("Total Bruto", f"R$ {total:,.2f}")
    k2.metric("Total Investido", f"R$ {total_investido:,.2f}")
    k3.metric("Lucro Líquido", f"R$ {total_liquido - total_investido:,.2f}")

    st.warning(f"⚠️ Desconto de IR: R$ {valor_ir:,.2f} ({porcentagem_ir}% sobre o lucro)")
    st.success(f"💰 Valor final disponível para saque: **R$ {total_liquido:,.2f}**")
