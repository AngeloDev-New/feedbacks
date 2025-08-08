
# 📄 feedback-bpk

Sistema de coleta de feedbacks desenvolvido no contexto do **Projeto Biopark**, com foco em **acessibilidade** e **processamento automatizado de dados**. O projeto oferece **duas formas complementares de coleta**:

- ✅ Uma aplicação web acessível e funcional desenvolvida em **Vue.js**.
- 🌐 Um **Google Forms** vinculado a uma planilha no **Google Sheets**, automatizado via **Google Colab**.

---

## 🔗 Repositório

📦 [ProjetoBiopark – Branch `Angelo`](https://github.com/GabrielSique1r4/ProjetoBiopark/tree/Angelo)

---

## 🌐 Abordagem 1 – Aplicação Web (Vue.js)

### 📦 Setup do Projeto

```bash
git clone -b Angelo https://github.com/GabrielSique1r4/ProjetoBiopark.git
cd ProjetoBiopark/feedback-bpk
npm install
```

### ▶️ Executar em modo desenvolvimento

```bash
npm run serve
```

### 🏁 Build para produção

```bash
npm run build
```

### 🧹 Lint (padronização de código)

```bash
npm run lint
```

### 📁 Estrutura do Projeto

```
feedback-bpk/
├── public/
├── src/
│   ├── assets/         # Imagens e arquivos estáticos
│   ├── components/     # Componentes Vue reutilizáveis
│   ├── views/          # Telas e páginas do app
│   ├── App.vue         # Componente raiz
│   └── main.js         # Arquivo principal de entrada
├── package.json
└── README.md
```

---

## 📝 Abordagem 2 – Google Forms + Sheets + Colab

### ✅ Objetivo

Oferecer uma **forma alternativa e inclusiva** de receber feedbacks, acessível até mesmo para usuários com baixa familiaridade tecnológica.

---

### 🧾 Google Forms

Um formulário simples e responsivo criado no Google Forms.

- Permite coleta anônima ou identificada.
- Pode ser usado em qualquer dispositivo.
- Alimenta automaticamente uma planilha no Google Sheets.

🔗 [Link para o Formulário Chagas](https://docs.google.com/forms/d/e/1FAIpQLSe7ALeeb1u4gPiJJ4YM8W55tSlwP8abfLeG5gyYE61oidyhIA/viewform?usp=header)
🔗 [Link para o Formulário Charles](https://docs.google.com/forms/d/e/1FAIpQLSdwoPyx1yOh3QEN3IHs-85rJXc8JaDVhRMuyLLJHoNmNMCYsQ/viewform?usp=header)

---

### 📊 Google Sheets

A planilha recebe os dados do formulário e serve como base de dados para análises, relatórios e exportações.

---

### 🤖 Google Colab – Automação

Utilizamos um notebook Python no Google Colab para automatizar o tratamento dos dados coletados.

🔗 [Notebook Colab](https://colab.research.google.com/drive/1-p-NjaGClMQQds0D-yFoZQ7yUzI--AKo?authuser=1)

#### Funcionalidades:

- Leitura da planilha em tempo real.
- Limpeza de dados (remover duplicados, entradas inválidas etc.).
- Geração de gráficos e relatórios.
- Exportação dos dados em outros formatos (CSV, PDF).
- Possibilidade de envio automático de e-mails.

#### Requisitos para uso:

- Conta Google com permissão na planilha.
- Autorização para usar as APIs do Google Drive e Sheets.
- Executar as células no Colab conforme instruções.

---

## 🔁 Fluxo de Funcionamento

```
[ Vue.js App ]        → Interface acessível e personalizada para coleta de feedback
[ Google Forms ]      → Alternativa inclusiva e universal de coleta

      ↓
[ Google Sheets ]     → Centralização dos dados coletados

      ↓
[ Google Colab ]      → Processamento automatizado, geração de relatórios e análises
```

---

## 🛠️ Tecnologias Usadas

- Vue.js
- Google Forms
- Google Sheets
- Google Colab (Python)
- HTML/CSS/JS
- Google APIs

---

## 📚 Referência Adicional

Para configurações mais avançadas do Vue CLI:  
🔗 [Vue CLI Docs](https://cli.vuejs.org/config/)

---

## 👨‍💻 Autoria

Projeto desenvolvido por Grupo 01 no contexto do **Projeto Integrador Biopark**.

---

## 📬 Contato

Para dúvidas, melhorias ou sugestões, entre em contato via GitHub Issues ou pelo e-mail angelo.dev.santos@gmail.com;
