import pdfplumber
import pandas as pd
import json
from pathlib import Path
import time
from google import genai 

#Coloque sua chave Api do gemini aqui
CHAVE_API = "SUA_API_KEY_AQUI" 
cliente = genai.Client(api_key=CHAVE_API)

def analisar_com_ia(texto, nome_arquivo):
    if not texto:
        return None

    prompt = f"""
    Você é um assistente acadêmico especialista em extração de dados.
    Analise o texto abaixo, que é o início de um artigo científico/acadêmico.
    
    Extraia as seguintes informações e retorne ESTRITAMENTE no formato JSON abaixo.
    Não inclua mais nenhum texto, formatação markdown ou explicações, apenas o JSON puro:
    
    {{
        "Título": "título completo do artigo",
        "Autor": "nome dos autores",
        "Data de Publicação": "ano de publicação, ex: 2023",
        "Resumo/Abstract": "texto completo do resumo",
        "Palavras-chave": "lista de palavras chave"
    }}
    
    Se alguma informação não for encontrada, preencha o valor com "Não encontrado".
    
    --- INÍCIO DO TEXTO ({nome_arquivo}) ---
    {texto}
    """
    
    try:
        resposta = cliente.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        
        texto_limpo = resposta.text.strip().replace('```json', '').replace('```', '').strip()
        
        dados_extraidos = json.loads(texto_limpo)
        
        dados_extraidos["Arquivo Origem"] = nome_arquivo
        
        return dados_extraidos
        
    except Exception as e:
        print(f"===Erro na IA ao processar {nome_arquivo}: {e}===")
        return {
            "Arquivo Origem": nome_arquivo,
            "Título": "Erro na IA",
            "Autor": "Erro na IA",
            "Data de Publicação": "Erro na IA",
            "Resumo/Abstract": "Erro na IA",
            "Palavras-chave": "Erro na IA"
        }

def exportar_para_planilha(lista_parametros, nome_arquivo_saida="Mapeamento_Artigos_IA.xlsx"):
    if not lista_parametros:
        print("=== Nenhum dado para salvar na planilha ===")
        return

    df = pd.DataFrame(lista_parametros)
    ordem_colunas = ["Arquivo Origem", "Título", "Autor", "Data de Publicação", "Resumo/Abstract", "Palavras-chave"]
    df = df[ordem_colunas]
    df.to_excel(nome_arquivo_saida, index=False)
    print(f"\n=== Planilha '{nome_arquivo_saida}' gerada com sucesso com {len(lista_parametros)} artigos! ===")

pasta = Path('./artigos')
artigos = []

print("Iniciando a extração dos arquivos\n")

for arquivo in pasta.iterdir():
    texto_extraido = ""
    
    if arquivo.suffix.lower() == '.pdf':
        try:
            with pdfplumber.open(arquivo) as pdf:
                paginas = pdf.pages[0:4] 
                for pagina in paginas:
                    texto = pagina.extract_text()
                    if texto:
                        texto_extraido += texto + "\n"
                print(f"Lendo e processando PDF: {arquivo.name}")
        except Exception as e:
            print(f"Erro ao ler PDF {arquivo.name}: {e}")

    elif arquivo.suffix.lower() == '.txt':
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                texto_extraido = f.read(15000)
                print(f"Lendo e processando TXT: {arquivo.name}")
        except Exception as e:
             print(f"Erro ao ler TXT {arquivo.name}: {e}")
             
    if texto_extraido:
        parametros_do_texto = analisar_com_ia(texto_extraido, arquivo.name)
        if parametros_do_texto:
            artigos.append(parametros_do_texto)
        print("Esperar 15sec")
        time.sleep(15)

exportar_para_planilha(artigos)