import os
from langchain_groq import ChatGroq
from pydantic_core import ValidationError
from modelagem import RelatorioAuditoria  # Certifique-se de que o nome do seu arquivo de schemas é modelagem.py

# 1. Inicializa o modelo da Groq usando o Llama 3.3 (que é excelente para lógica jurídica)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.1)

# 2. Configura a saída estruturada com o Pydantic da mesma forma!
auditor_estruturado = llm.with_structured_output(RelatorioAuditoria)

def analisar_contrato(texto_contrato: str) -> RelatorioAuditoria:
    """Instrui o agente a realizar uma auditoria rigorosa com base nas regras jurídicas vigentes."""
    print("\n🔍 [Agente Auditor] Iniciando auditoria de conformidade via Groq...")
    
    prompt = f"""
    Você é um Auditor Jurídico Sênior e Especialista em Compliance e LGPD.
    Sua missão é realizar uma varredura minuciosa no texto do contrato fornecido abaixo para identificar riscos contratuais, brechas e inconformidades regulatórias.

    REGRAS DE ANÁLISE:
    1. LGPD: O contrato envolve compartilhamento de dados? Se sim, há cláusulas de segurança da informação e responsabilidades claras?
    2. Rescisão & Multas: Existem penalidades abusivas ou desproporcionais? A rescisão é unilateral e sem aviso prévio adequado?
    3. Prazos & Vigência: Há renovação automática ad eternum sem possibilidade de cancelamento simples?
    
    Texto do contrato a ser auditado:
    ---
    {texto_contrato}
    ---
    
    Retorne a estrutura exata do Pydantic RelatorioAuditoria com rigor e fidelidade técnica.
    """
    
    try:
        resultado = auditor_estruturado.invoke(prompt)
        return resultado
    except ValidationError as e:
        print(f"⚠️ Erro de validação de dados: {str(e)}")
        raise e