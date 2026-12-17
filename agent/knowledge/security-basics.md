# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais para apoiar a análise de vulnerabilidades em aplicações.

## 1. Vulnerabilidade

É uma falha ou fraqueza em um sistema, aplicação ou código que pode ser explorada e comprometer sua segurança.

Exemplos:

- SQL Injection.
- Cross-Site Scripting (XSS).
- Senhas armazenadas sem proteção adequada.
- Falhas de autenticação e autorização.

## 2. Ameaça

É qualquer situação, agente ou evento que tenha potencial para explorar uma vulnerabilidade e causar danos a um sistema.

Exemplo: uma pessoa tentando explorar uma falha de SQL Injection para acessar dados de um banco de dados.

## 3. Risco

É a possibilidade de uma ameaça explorar uma vulnerabilidade e causar algum impacto.

A avaliação de risco considera principalmente:

- Probabilidade de exploração.
- Impacto causado pela exploração.

## 4. Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade

Garante que somente pessoas autorizadas tenham acesso às informações.

### Integridade

Garante que os dados não sejam modificados de maneira indevida.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessário.

## 5. Boas práticas de segurança

- Validar e sanitizar entradas recebidas dos usuários.
- Utilizar consultas parametrizadas para evitar SQL Injection.
- Armazenar senhas utilizando funções de hash apropriadas.
- Implementar autenticação e autorização corretamente.
- Manter dependências e sistemas atualizados.
- Não expor informações sensíveis em mensagens de erro.
- Aplicar o princípio do menor privilégio.
- Realizar testes de segurança em ambientes autorizados.

## 6. Análise de vulnerabilidades

Ao analisar uma vulnerabilidade, considere:

1. Identificação: qual é a falha encontrada?
2. Impacto: quais danos ela pode causar?
3. Probabilidade: qual é a possibilidade de exploração?
4. Severidade: classifique como baixa, média, alta ou crítica.
5. MITRE ATT&CK: identifique uma técnica relacionada, quando aplicável.
6. Correção: apresente uma solução segura.
7. Validação: verifique se a correção resolveu o problema.
