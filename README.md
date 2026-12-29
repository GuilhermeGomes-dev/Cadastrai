# 📇 Cadastraí

> Um sistema de cadastro que **nasce no terminal e cresce versão a versão** até virar API com banco de dados —
> e em que **cada versão usa apenas o conceito que eu já aprendi em aula**.
> Este repositório é, ao mesmo tempo, um produto em construção e o registro público da minha evolução como desenvolvedor.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/versionado%20com-Git-F05032?logo=git&logoColor=white)
![Status](https://img.shields.io/badge/status-v0.1%20conclu%C3%ADda-brightgreen)

---

## 🚀 Como rodar

1. Tenha o **Python 3** instalado.
2. No terminal, dentro da pasta do projeto:
   ```bash
   python cadastrai.py
   ```
3. No menu, escolha uma opção:
   - `1` — cadastrar uma pessoa (responda às perguntas do programa);
   - `2` — ver ficha (ainda não salva dados entre execuções);
   - `3` — sair.

## 🧱 O que a v0.1 faz

- **Menu** com três opções, escolhidas por `if/elif/else`.
- **Validação** antes dos cálculos: altura e peso maiores que zero, idade igual ou maior que zero, data no formato `DD/MM/AAAA` com números.
- **Aviso de menor de idade** (abaixo de 18 anos), sem cálculo de IMC.
- **Cores no terminal**: aviso em amarelo, erro em vermelho negrito.
- Mantém tudo da v0.0: coleta, cálculos (ano de nascimento, dias de vida, altura em cm, IMC), formatação e "raio-X" dos dados.

### Exemplo de saída (ficha, opção 1)

```
==========================================
             FICHA DE CADASTRO
==========================================
Nome: Guilherme
Idade: 25
Altura: 1.72m
Peso: 77.25kg
Cidade que nasceu: Salvador
Data de nascimento: 21/08/2001
IMC: 26.1
==========================================
           INFORMAÇÕES CALCULADAS
==========================================
 1. Você nasceu no ano de: 2001
 2. Você tem 9125 dias de vida aproximadamente
 3. Sua altura em centímetros: 172cm
==========================================
Nome é só números ? False
Nome é letras (sem espaços) ? True
Nome é capitalizado ? True
Nome em maiúsculo: GUILHERME
Email é alfanumérico ? False
Posição do @: 19 e posição do .: 25
```

## 🧭 Por que este projeto existe

Eu vim da **Química** (UFBA, com Iniciação Científica) para o **desenvolvimento de software**, e decidi aprender do jeito que funciona para mim: **construindo um projeto real, versão por versão**, em que cada versão só usa o conceito que acabou de ser aprendido na aula. Nada de código copiado de tutorial: o histórico de commits **é** o meu currículo em construção.

## 🗺️ Roadmap de versões

| Versão | Conceito que entra | Status |
|---|---|---|
| **v0.0** | tipos primitivos, conversão, f-strings, operadores, strings e a primeira condição | ✅ **concluída (28/12/2026)** |
| **v0.1** | menu e validações com `if/elif/else` | ✅ **concluída (29/12/2026)** |
| v0.2 | repetição com `while` | ⏳ |
| v0.3 | vários cadastros com **listas** e `for` | ⏳ |
| v0.4 | **dicionários** e busca por nome | ⏳ |
| v0.5 | refatoração com **funções** | ⏳ |
| v0.6 | persistência em **arquivo** | ⏳ |
| v0.7 | **POO** (classes, herança, polimorfismo) | ⏳ |
| v0.8 | **SQL** (banco de dados) | ⏳ |
| v0.9 | **API** + deploy | ⏳ |
| v1.0 | **testes automatizados** + frontend | ⏳ |

## ⚠️ Limitações conhecidas (v0.1)

- Letras em **altura** ou **peso** ainda interrompem o programa. Esse tratamento fica para uma versão futura.
- O programa pede todos os dados antes de avisar um erro e não repete a pergunta. Repetir a pergunta é o próximo passo (v0.2).
- A idade é digitada separadamente e não é conferida com a data de nascimento.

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
