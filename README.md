# 📄 Mapeamento Automático de Artigos Acadêmicos com IA (Gemini)

Este projeto é uma automação em Python desenvolvida para ler uma pasta contendo artigos científicos (em formato `.pdf` e `.txt`), extrair o texto de suas páginas iniciais e utilizar a inteligência artificial do Google (Gemini API) para minerar dados específicos. O resultado final é exportado automaticamente para uma planilha estruturada em Excel.

Os dados extraídos de cada artigo são:
- **Título**
- **Autor(es)**
- **Data de Publicação**
- **Resumo/Abstract**
- **Palavras-chave**

---

## ⚙️ Pré-requisitos

Para que o programa funcione corretamente, você precisará ter:
- **Python 3.8+** instalado em sua máquina.
- Uma chave de API gratuita do Google Gemini, que pode ser gerada no [Google AI Studio](https://aistudio.google.com/).

---

## 📦 Instalação das Dependências

O projeto utiliza bibliotecas específicas para leitura de PDFs, manipulação de dados em tabelas e comunicação com a IA do Google.

Abra o seu terminal e execute o comando abaixo para instalar todas as dependências necessárias:

```bash
pip install pdfplumber pandas openpyxl google-genai
(Nota: O openpyxl é a biblioteca que o pandas utiliza nos bastidores para exportar os dados para o formato .xlsx).

📁 Estrutura do Projeto
Certifique-se de que a estrutura de pastas do seu projeto esteja organizada da seguinte forma antes de rodar o código:

Plaintext
seu_repositorio/
│
├── artigos/                  # Crie esta pasta e coloque seus artigos (.pdf e .txt) aqui
│   ├── artigo_1.pdf
│   ├── artigo_2.pdf
│   └── documento.txt
│
├── pdfreader.py              # O script Python principal
└── README.md                 # Este arquivo de documentação
🔑 Configuração da API Key
Antes de executar o script, você precisa inserir a sua Chave de API do Google diretamente no código.

Gere a sua chave no Google AI Studio. Recomenda-se usar uma conta @gmail.com pessoal para evitar bloqueios de cota corporativa ou institucional.

Abra o arquivo do script Python (pdfreader.py).

Localize a configuração do cliente e substitua "SUA_API_KEY_AQUI" pela sua chave gerada:

Python
# CONFIGURAÇÃO DA IA
from google import genai

CHAVE_API = "AIzaSyB-SuaChaveGeradaNoGoogleAqui..." 
cliente = genai.Client(api_key=CHAVE_API)
🚀 Como Executar
Com as dependências instaladas, os arquivos na pasta e a API Key configurada, basta rodar o script no seu terminal:

Bash
python pdfreader.py
O programa exibirá no console qual arquivo está sendo lido no momento e o status do timer de espera. Ao final do processamento, uma planilha chamada Mapeamento_Artigos_IA.xlsx será criada automaticamente na raiz do projeto.

⚠️ Tratamento de Erros e Limites da API (Rate Limits)
Este script foi desenhado para lidar com as restrições da camada gratuita (Free Tier) da API do Gemini:

Pausa de 15 Segundos (time.sleep(15)): A API gratuita possui um limite estrito de requisições por minuto (RPM). O script possui uma pausa intencional após o processamento de cada artigo. Não remova esta pausa, ou o Google bloqueará a execução retornando o erro 429 RESOURCE_EXHAUSTED.

Limites Diários (Limit: 0 / Quota Exceeded): Se você processar muitos artigos no mesmo dia, sua chave pode atingir o limite diário. Caso isso ocorra, o script registrará um erro na planilha para aquele artigo específico. Para contornar, aguarde a virada do dia, gere uma nova API Key em outro projeto do Google Cloud ou configure uma conta de faturamento (o custo de processamento por token de texto é extremamente baixo).

Otimização de Leitura: O script está configurado para ler apenas as 4 primeiras páginas de cada PDF (pdf.pages[0:4]). Isso economiza tempo e limite de tokens da API, pois essas páginas já contêm capa, sumário, título, autores e abstract na grande maioria dos periódicos científicos.