# 💕 Surpresa Dia dos Namorados — Samira

App personalizado com contador de namoro ao vivo + QR Code surpresa.

---

## 🚀 Como colocar no ar (passo a passo)

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Teste localmente
```bash
streamlit run app.py
```
Acesse http://localhost:8501 para ver o app.

---

### 3. Publique de graça no Streamlit Cloud

1. Crie uma conta em https://streamlit.io (grátis)
2. Suba os arquivos para um repositório no GitHub (pode ser privado):
   - `app.py`
   - `requirements.txt`
3. No Streamlit Cloud, clique em **"New app"**
4. Conecte seu repositório e selecione `app.py`
5. Clique em **Deploy** — em ~2 minutos estará online!
6. Você receberá uma URL tipo: `https://seuapp.streamlit.app`

---

### 4. Gere o QR Code da surpresa

Após obter a URL do Streamlit Cloud:

1. Abra o arquivo `gerar_qrcode.py`
2. Edite a linha:
   ```python
   APP_URL = "https://SEU_APP_URL_AQUI.streamlit.app"
   ```
   Coloque a URL real do seu app.

3. Execute:
   ```bash
   python gerar_qrcode.py
   ```
4. Um arquivo `qrcode_samira.png` será criado!

---

### 5. Imprima ou envie o QR Code 🎁

- **Imprima** em papel e dê como presente físico
- **Envie** pelo WhatsApp como imagem
- **Envolva** em um cartão de presente
- Quando ela escanear... vai abrir o app surpresa! 💕

---

## 📂 Arquivos

| Arquivo | Descrição |
|---|---|
| `app.py` | App principal (Streamlit) |
| `gerar_qrcode.py` | Gerador do QR Code |
| `requirements.txt` | Dependências Python |

---

## 💡 Personalizações

No `app.py` você pode:
- Mudar o **nome da namorada**: variável `PARTNER_NAME`
- Mudar a **data de início**: variável `START_DATE`
- Adicionar **fotos reais**: substitua os emojis da galeria por `st.image()`
- Editar a **carta** na seção "Love Letter"
- Adicionar mais **memórias** na timeline

---

*Feito com amor para o Dia dos Namorados 🌹*
