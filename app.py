import streamlit as st
from leitor import extrair_texto_contrato
from agentes import analisar_contrato

# Configuração de Layout
st.set_page_config(page_title="Auditor de Contratos & Compliance", page_icon="⚖️", layout="wide")

st.title("⚖️ Assistente de Auditoria de Contratos & Compliance")
st.markdown("---")
st.markdown("""
    Faça o upload do contrato em formato **PDF** ou **TXT** para iniciar uma varredura automática de riscos legais, 
    cláusulas abusivas e conformidade com a LGPD.
""")

# Componente de Upload de Arquivo
arquivo_carregado = st.file_uploader("Selecione o arquivo do contrato", type=["pdf", "txt"])

if arquivo_carregado is not None:
    # Mostra um botão para confirmar e iniciar o processamento
    if st.button("🚀 Iniciar Auditoria Avançada", use_container_width=True):
        with st.spinner("🕵️‍♂️ Lendo documento e executando análise de riscos jurídicos..."):
            try:
                # 1. Extração de texto usando o leitor.py
                texto_bruto = extrair_texto_contrato(arquivo_carregado)
                
                # Validação rápida de conteúdo
                if len(texto_bruto.strip()) < 50:
                    st.error("O arquivo enviado parece estar vazio ou não contém caracteres suficientes para análise.")
                else:
                    # 2. Execução do Agente Auditor via agentes.py
                    relatorio = analisar_contrato(texto_bruto)
                    
                    st.success("✅ Auditoria concluída com sucesso!")
                    st.markdown("### 📊 Painel de Controle de Riscos")
                    
                    # Layout em colunas para os KPIs principais
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        # KPI de Score Geral com barra de progresso
                        st.metric("Score de Conformidade", f"{relatorio.score_geral} / 100")
                        st.progress(relatorio.score_geral / 100)
                        
                    with col2:
                        # KPI de Status LGPD
                        status_lgpd = relatorio.conformidade_lgpd.upper()
                        st.write("**Conformidade LGPD:**")
                        if "NÃO CONFORME" in status_lgpd or "NAO CONFORME" in status_lgpd:
                            st.error(status_lgpd)
                        elif "PARCIALMENTE" in status_lgpd:
                            st.warning(status_lgpd)
                        else:
                            st.success(status_lgpd)
                            
                    with col3:
                        st.write("**Aviso de Penalidades:**")
                        st.info(relatorio.multas_e_penalidades)
                    
                    # Detalhes da justificativa de LGPD
                    with st.expander("📝 Detalhes da Auditoria de LGPD"):
                        st.write(relatorio.justificativa_lgpd)
                        
                    st.markdown("---")
                    st.markdown("### 🔍 Cláusulas Críticas e Pontos de Atenção")
                    
                    # Listagem de cláusulas de risco identificadas
                    if not relatorio.clausulas_criticas:
                        st.balloons()
                        st.success("Nenhum risco relevante foi mapeado! O contrato parece seguro para assinatura.")
                    else:
                        for idx, risco in enumerate(relatorio.clausulas_criticas):
                            nivel = risco.nivel_risco.upper()
                            
                            # Define cores e títulos com base no nível de risco
                            if "ALTO" in nivel:
                                cor_header = "🔴 RISK ALTO"
                                estilo_box = st.error
                            elif "MEDIO" in nivel or "MÉDIO" in nivel:
                                cor_header = "🟡 RISK MÉDIO"
                                estilo_box = st.warning
                            else:
                                cor_header = "🔵 RISK BAIXO"
                                estilo_box = st.info
                                
                            with st.container():
                                # Exibe uma caixa visual para cada cláusula de risco
                                estilo_box(f"**{cor_header} - Cláusula: {risco.clausula}**")
                                
                                # Cria colunas internas para mostrar o antes e o depois
                                col_texto, col_justificativa = st.columns(2)
                                
                                with col_texto:
                                    st.markdown("**Texto Original no Contrato:**")
                                    st.caption(f"\"{risco.texto_original}\"")
                                    
                                with col_justificativa:
                                    st.markdown("**Por que é um risco?**")
                                    st.write(risco.justificativa)
                                    st.markdown("**Sugestão de Nova Redação (Correção):**")
                                    st.code(risco.sugestao_correcao, language="text")
                                    
                                st.markdown("---")
                                
            except Exception as e:
                st.error(f"Erro ao processar o contrato: {str(e)}")