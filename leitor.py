from pypdf import PdfReader
import io

def extrair_texto_contrato(arquivo_carregado) -> str:
    """
    Recebe um arquivo vindo do Streamlit (BytesIO) e extrai o texto bruto,
    suportando arquivos TXT e PDF.
    """
    nome_arquivo = arquivo_carregado.name.lower()
    
    if nome_arquivo.endswith('.txt'):
        # Lê o arquivo TXT decodificando para string UTF-8
        bytes_data = arquivo_carregado.read()
        return bytes_data.decode("utf-8", errors="ignore")
        
    elif nome_arquivo.endswith('.pdf'):
        # Lê o PDF página por página usando pypdf
        pdf_reader = PdfReader(io.BytesIO(arquivo_carregado.read()))
        texto_completo = []
        for pagina in pdf_reader.pages:
            texto_pagina = pagina.extract_text()
            if texto_pagina:
                texto_completo.append(texto_pagina)
        return "\n".join(texto_completo)
        
    else:
        raise ValueError("Formato de arquivo não suportado. Envie apenas PDF ou TXT.")