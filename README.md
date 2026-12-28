# 📇 Cadastraí

> Um sistema de cadastro que **nasce no terminal e cresce versão a versão** até virar API com banco de dados —
> e em que **cada versão usa apenas o conceito que eu já aprendi em aula**.
> Este repositório é, ao mesmo tempo, um produto em construção e o registro público da minha evolução como desenvolvedor.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/versionado%20com-Git-F05032?logo=git&logoColor=white)
![Status](https://img.shields.io/badge/status-v0.0%20conclu%C3%ADda-brightgreen)

---

## 🚀 Como rodar

1. Tenha o **Python 3** instalado.
2. No terminal, dentro da pasta do projeto:
   ```bash
   python cadastrai.py
   ```
3. Responda às perguntas do programa (nome, idade, altura, cidade, data de nascimento, peso, ano atual e e-mail).

## 🧱 O que a v0.0 faz

- **Coleta** nome, idade, altura, peso, cidade e data de nascimento com conversão de tipos (`int`, `float`).
- **Calcula** ano de nascimento, dias de vida, altura em centímetros e **IMC** (`peso / altura ** 2`).
- **Formata** a ficha com largura única, títulos centralizados e valores alinhados (f-strings com máscara).
- Faz o **"raio-X"** do que foi digitado: `type()` de cada campo e testes `.isnumeric()`, `.isalpha()`, `.istitle()`, `.isspace()`.
- **Analisa o e-mail**: `.isalnum()` + posições de `@` e `.` com `str.find()`, interpretadas por uma condição `if/else`.
- **Normaliza a data** para `DD/MM/AAAA` (máscaras `{dia:02d}/{mes:02d}/{ano:04d}`).

### Exemplo de saída

```
==================================================
                FICHA DE CADASTRO
==================================================
Nome: Marcos
Idade: 55
Altura: 1.82m
Peso: 82.25kg
Cidade que nasceu: Salvador
Data de nascimento: 02/08/1971
==================================================
IMC: 24.83
==================================================

==================================================
              INFORMAÇÕES CALCULADAS
==================================================
 1. Você nasceu no ano de: 1971
 2. Você tem 20.075 dias de vida aproximadamente
 3. Sua altura em centímetros: 182cm
==================================================

==================================================
Tipo da idade: <class 'int'>
Tipo do nome: <class 'str'>
Tipo da altura: <class 'float'>
Nome é só números ? False
Nome é letras (sem espaços) ? True
Nome é capitalizado ? True
Nome em maiúsculo: GUILHERME
Nome é só espaço ? False
Email é alfanumérico ? False
Posições localizadas do @: 19 e posição localizada do .: 25
==================================================
```

## 🧭 Por que este projeto existe

Eu vim da **Química** (UFBA, com Iniciação Científica) para o **desenvolvimento de software**, e decidi aprender do jeito que funciona para mim: **construindo um projeto real, versão por versão**, em que cada versão só usa o conceito que acabou de ser aprendido na aula. Nada de código copiado de tutorial: o histórico de commits **é** o meu currículo em construção.

## 🗺️ Roadmap de versões

| Versão | Conceito que entra | Status |
|---|---|---|
| **v0.0** | tipos primitivos, conversão, f-strings, operadores, strings e a primeira condição | ✅ **concluída (28/12/2026)** |
| v0.1 | menu e validações com `if/elif/else` | ⏳ |
| v0.2 | repetição com `while` | ⏳ |
| v0.3 | vários cadastros com **listas** e `for` | ⏳ |
| v0.4 | **dicionários** e busca por nome | ⏳ |
| v0.5 | refatoração com **funções** | ⏳ |
| v0.6 | persistência em **arquivo** | ⏳ |
| v0.7 | **POO** (classes, herança, polimorfismo) | ⏳ |
| v0.8 | **SQL** (banco de dados) | ⏳ |
| v0.9 | **API** + deploy | ⏳ |
| v1.0 | **testes automatizados** + frontend | ⏳ |

## 🧰 Convenções deste repositório

- **Commits semânticos:** `feat:` (novo) · `fix:` (correção) · `style:` (formatação) · `docs:` (documentação) · `refactor:` (reorganização) · `chore:` (limpeza).
- **Uma versão por conceito** — e uma **tag** (`v0.0`, `v0.1`, …) por versão fechada.
- **Todo recurso é testado com entrada boa E entrada ruim** antes de ser commitado.
- Mudanças documentadas no [`CHANGELOG.md`](CHANGELOG.md) (formato *Keep a Changelog*).

## 🛠️ Tecnologias

- **Python 3** · **Git & GitHub**

## 📝 Autor

**Guilherme Gomes** — estudante de Análise e Desenvolvimento de Sistemas (UniJorge, turma fev/2027), em transição da Química para o desenvolvimento **backend/full stack**.
🔗 GitHub: [github.com/GuilhermeGomes-dev](https://github.com/GuilhermeGomes-dev)