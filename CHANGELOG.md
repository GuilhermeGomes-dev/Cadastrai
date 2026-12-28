# 📝 Changelog

Todas as mudanças relevantes deste projeto são documentadas neste arquivo.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) · versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [v0.0] - 2026-12-28

Primeira versão pública: ficha de cadastro no terminal, com cálculos, formatação e "raio-X" dos dados digitados.

### Added

- Ficha de cadastro no terminal: nome, idade, altura, peso, cidade e data de nascimento, com conversão de tipos (`int`, `float`).
- Cálculos derivados: ano de nascimento, dias de vida, altura em centímetros e IMC (`peso / altura ** 2`).
- "Raio-X" dos dados com `type()` e métodos `.isnumeric()`, `.isalpha()`, `.istitle()` e `.isspace()`.
- Análise de e-mail: `.isalnum()` e posições de `@` e `.` com `str.find()`, interpretadas por condição `if/else`.
- Data de nascimento normalizada para `DD/MM/AAAA` (máscaras `{dia:02d}/{mes:02d}/{ano:04d}`).
- Formatação com largura única (`linha = '=' * 50`), títulos centralizados e valores alinhados via f-string.
- `.gitignore` cobrindo `.venv/`, `.idea/`, `__pycache__/` e arquivos de sistema.
- `README.md` com instruções de uso, exemplo de saída e roadmap de versões.

### Changed

- Arquivo principal renomeado de `cadastraí.py` para `cadastrai.py` (sem acento, por portabilidade).
- Saída do "raio-X" rotulada — nenhum valor solto na tela.
- Unidades e precisão padronizadas (`kg`, `m` com 2 casas, IMC com 1 casa, altura em cm sem casas).

### Fixed

- Precedência do cálculo do IMC: `peso / altura * altura` retornava o próprio peso; corrigido para `peso / (altura ** 2)`.
- Rótulos do "raio-X" associados aos métodos errados (`isnumeric` no lugar de `isalpha` e vice-versa).

### Removed

- Snapshot duplicado `v0.0-dia1.py` — o histórico das versões antigas vive no Git (`git show a09d5f4`).

---

<!--
Modelo para as próximas versões:

## [v0.1] - AAAA-MM-DD
### Added
### Changed
### Fixed
### Removed
-->

[v0.0]: https://github.com/GuilhermeGomes-dev/Cadastrai/tree/v0.0