# Dashboard de Salários na Área de Dados

Este repositório contém um app Streamlit (`app.py`) que analisa salários na área de dados.

Pré-requisitos
- Python 3.10+ (recomendo 3.11)
- Dependências listadas em `requirements.txt`

Instalação local (testes)
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py --server.headless true
```

Deploy no Streamlit Community Cloud (recomendado)
1. Crie um repositório no GitHub e faça push do conteúdo deste projeto.
2. Acesse https://streamlit.io/cloud e conecte sua conta GitHub.
3. Crie um novo app apontando para o repositório e a branch principal.
4. Se necessário, informe o `requirements.txt` e a comando de inicialização padrão (`streamlit run app.py`).

Alternativa rápida com ngrok (modo temporário)
1. Rode o app local:
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501 --server.headless true
```
2. Em outra janela, rode ngrok:
```bash
ngrok http 8501
```
3. Compartilhe a URL pública gerada pelo ngrok.

Dicas de segurança
- Evite expor seu PC diretamente para a internet; prefira Streamlit Cloud ou ngrok para testes.

Se quiser, eu posso:
- Gerar o repositório GitHub e dar os comandos `git` para fazer push daqui.
- Preparar arquivos extras (Procfile, runtime) se preferir deploy em outra plataforma.
