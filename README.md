# Bot Extraindo Dados

![Python CI](https://github.com/Manu8229/bot-extraindo-dados/actions/workflows/python-app.yml/badge.svg)
![License](https://img.shields.io/github/license/Manu8229/bot-extraindo-dados)

Este projeto tem como objetivo automatizar a extração de dados de arquivos HTML, facilitando a coleta e o processamento de informações estruturadas para diferentes finalidades.

## Funcionalidades
- Leitura e captura de dados de arquivos HTML.
- Processamento e organização dos dados extraídos.
- Possibilidade de adaptação para diferentes formatos de HTML.

## Estrutura do Projeto
- `capturar_html.py`: Script principal responsável pela extração dos dados.
- `Agenda.html`, `agenda_tabela.html`: Exemplos de arquivos HTML utilizados para teste.
- `HTML.txt`, `TEST.txt`: Arquivos de apoio e exemplos de dados.

## Como usar
1. Clone este repositório (ou faça o download dos arquivos):

```bash
git clone https://github.com/Manu8229/bot-extraindo-dados.git
cd bot-extraindo-dados
```

2. (Opcional) Crie e ative um ambiente virtual:

```bash
python -m venv venv
venv\Scripts\Activate.ps1  # PowerShell
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o script `capturar_html.py` para iniciar a extração dos dados:

```bash
python capturar_html.py
```

5. Adapte os arquivos HTML conforme necessário para o seu caso de uso.

## Requisitos
- Python 3.x

## Contribuição
Sinta-se à vontade para abrir issues ou enviar pull requests com melhorias, correções ou novas funcionalidades.

## Licença
Este projeto está sob a licença MIT.

gh auth login
