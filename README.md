# DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

## Sobre o projeto

Este projeto consiste na evolução do DIO Agent, um mentor de tecnologia especializado em apoiar estudantes durante o aprendizado.

A melhoria implementada adiciona uma especialização em Segurança de Aplicações (AppSec), permitindo identificar, analisar, avaliar e orientar a correção de vulnerabilidades em aplicações.

## Objetivo

Desenvolver um agente capaz de orientar análises de segurança, explicar riscos e recomendar correções, incentivando boas práticas de desenvolvimento seguro.

## Arquivos criados

- `skills/vulnerability-analysis/SKILL.md` — roteiro de análise de vulnerabilidades.
- `skills/vulnerability-analysis/README.md` — documentação da skill.
- `agent/knowledge/security-basics.md` — conceitos fundamentais de segurança.
- `lab/app.py` — laboratório Python para demonstração de SQL Injection.

## Arquivos alterados

- `agent/persona.md` — inclusão da especialização em AppSec.
- `AGENTS.md` — registro da nova skill na tabela de habilidades.

## Testes realizados

### 1. SQL Injection

Foi desenvolvida uma aplicação local utilizando Python e SQLite para demonstrar uma vulnerabilidade de SQL Injection.

A entrada manipulada permitiu alterar a lógica da consulta e retornar registros da tabela.

### 2. Correção da vulnerabilidade

A consulta vulnerável foi substituída por uma consulta parametrizada utilizando placeholders (`?`), impedindo que a entrada do usuário alterasse a estrutura SQL.

### 3. Reconhecimento da especialização

O Hermes Agent foi utilizado para verificar se o DIO Agent reconhecia os arquivos de personalidade, conhecimento e skill.

### 4. Análise de código

O agente analisou a aplicação corrigida e identificou corretamente o uso de consulta parametrizada, sem afirmar a existência de uma vulnerabilidade não confirmada.

### 5. Contexto e autorização

Foi apresentado um cenário de servidor Ubuntu exposto à internet. O agente perguntou sobre autorização antes de sugerir procedimentos.

## Melhoria implementada

Foi criado um formato padronizado para as análises:

1. Vulnerabilidade.
2. Impacto.
3. Probabilidade.
4. Severidade.
5. MITRE ATT&CK, quando aplicável.
6. Correção.
7. Validação.

## Como executar

1. Clone ou baixe este repositório.
2. Abra a pasta do projeto em um ambiente compatível com `AGENTS.md`.
3. Utilize o Hermes Agent ou outro harness compatível.
4. Solicite uma análise de vulnerabilidade em um código de laboratório.

Para executar o laboratório Python:

```bash
cd lab
python app.py
```

## Segurança

Os testes devem ser realizados somente em aplicações próprias ou ambientes com autorização explícita.

## Tecnologias utilizadas

- Python
- SQLite
- Markdown
- Hermes Agent
- Git e GitHub

## Considerações finais

A especialização desenvolvida busca tornar o DIO Agent mais preparado para orientar estudantes em segurança de aplicações, promovendo aprendizado prático, análise de riscos e desenvolvimento seguro.
