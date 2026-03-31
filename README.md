📄 Mapeamento Automático de Artigos Acadêmicos com IA (Gemini)
Este projeto é uma automação em Python desenvolvida para ler uma pasta contendo artigos científicos (em formato .pdf e .txt), extrair o texto de suas páginas iniciais e utilizar a inteligência artificial do Google (Gemini) para minerar dados específicos. O resultado final é exportado automaticamente para uma planilha Excel.

Os dados extraídos de cada artigo são:

Título

Autor(es)

Data de Publicação

Resumo/Abstract

Palavras-chave

⚙️ Pré-requisitos
Para que o programa funcione corretamente, você precisará ter instalado em sua máquina:

Python 3.8 ou superior.

Uma conta no Google AI Studio para gerar uma API Key (Chave de API) gratuita.

📦 Instalação das Dependências
O projeto utiliza bibliotecas específicas para leitura de PDFs, manipulação de dados em tabelas e comunicação com a IA do Google.

Abra o seu terminal e execute o comando abaixo para instalar todas as dependências necessárias:

Bash
pip install pdfplumber pandas openpyxl google-genai

📁 Estrutura do Projeto
Certifique-se de que a estrutura de pastas do seu projeto esteja exatamente assim antes de rodar o código:

Plaintext
seu_projeto/
│
├── artigos/                  # Crie esta pasta e coloque seus 29 artigos (.pdf e .txt) aqui
│   ├── artigo_1.pdf
│   ├── artigo_2.pdf
│   └── documento.txt
│
├── seu_script.py             # O arquivo Python contendo o código de extração
└── README.md                 # Este arquivo de documentação

🔑 Configuração da API Key
Antes de executar o script, você precisa inserir a sua Chave de API do Google.

Gere a sua chave no Google AI Studio. Recomenda-se gerar utilizando uma conta @gmail.com pessoal para evitar bloqueios de cota corporativa/institucional.

Abra o arquivo do script Python.

Localize a variável CHAVE_API e substitua "SUA_API_KEY_AQUI" pela sua chave gerada

🚀 Como Executar
Com as dependências instaladas, os artigos na pasta e a API Key configurada, basta rodar o script no seu terminal:

Bash
python seu_script.py
O programa avisará no console qual arquivo está sendo lido no momento. Ao final do processamento de todos os arquivos, uma planilha chamada Mapeamento_Artigos_IA.xlsx será criada automaticamente na mesma pasta do script.

⚠️ Observações Importantes (Rate Limits)
Pausa de 15 Segundos: A API do Gemini na sua camada gratuita possui um limite estrito de requisições por minuto (RPM). O script possui um comando time.sleep(15) intencional após o processamento de cada artigo. Não remova esta pausa, ou o Google bloqueará a execução retornando o erro 429 RESOURCE_EXHAUSTED.

Limites Diários (Limit: 0 / Quota Exceeded): Se você processar muitos artigos no mesmo dia usando a camada gratuita, a sua chave pode atingir o limite diário. Caso isso ocorra, você precisará gerar uma nova API Key em outro projeto/conta, aguardar o dia seguinte, ou adicionar um cartão de crédito no Google Cloud para habilitar o modo "Pay-as-you-go" (cujo custo é de frações de centavos por leitura).

Páginas Lidas: Para otimizar o tempo e o custo de tokens da IA, o script está configurado para ler apenas as 4 primeiras páginas de cada PDF (pdf.pages[0:4]). Isso é suficiente para 99% dos artigos acadêmicos, pois cobrem a capa, sumário, título, autores e o abstract.