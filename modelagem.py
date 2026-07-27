from pydantic import BaseModel, Field
from typing import List

class ClausulaRisco(BaseModel):
    clausula: str = Field(description="Titulo da clausula analisada")
    texto_original: str = Field(description="Trecho original do contrato")
    nivel_risco: str = Field(description="Nivel (BAIXO, MEDIO ou ALTO)")
    justificativa: str = Field(description="Justificativa do risco")
    sugestao_correcao: str = Field(description="Proposta de correcao")
class RelatorioAuditoria(BaseModel):
    conformidade_lgpd: str = Field(description="Status LGPD (CONFORME, PARCIALMENTE ou NAO CONFORME)")
    justificativa_lgpd: str = Field(description="Detalhes da analise LGPD")
    multas_e_penalidades: str = Field(description="Detalhamento financeiro")
    clausulas_criticas: List[ClausulaRisco] = Field(description="Clausulas com risco")
    score_geral: int = Field(description="Score de 0 a 100")