# TECHFLOW CORE
# QUADRO KANBAN INDIVIDUAL

**Projeto:** TechFlow Core  
**Responsável:** Ana Beatriz  
**Metodologia:** Kanban  
**Versão:** 1.1  
**Data de atualização:** 03/12/2026

---

## 1. OBJETIVO

Organizar e acompanhar as atividades do projeto TechFlow Core, permitindo visualizar o andamento das etapas, controlar os prazos e acompanhar os checkpoints definidos no POP.

## 2. QUADRO KANBAN

### COLUNA 1 – BACKLOG

*Tarefas planejadas para execução futura.*

| ID | Atividade | Prioridade | Checkpoint |
|---|---|---|---|
| T13 | Próxima etapa do projeto, conforme POP | Alta | Conforme POP |
| T14 | Preparação da entrega final e apresentação | Alta | 08/12/2026 |

### COLUNA 2 – A FAZER

*Tarefas que aguardam início.*

| ID | Atividade | Prioridade | Checkpoint |
|---|---|---|---|
| - | Nenhuma tarefa pendente registrada no momento | - | - |

### COLUNA 3 – EM ANDAMENTO

*Tarefas que estão sendo executadas.*

| ID | Atividade | Prioridade | Checkpoint |
|---|---|---|---|
| T12.1 | Registrar a declaração de Code Freeze no TESTES.md | Alta | 03/12/2026 |

### COLUNA 4 – EM VALIDAÇÃO IA

*Tarefas aguardando revisão.*

| ID | Atividade | Prioridade | Checkpoint |
|---|---|---|---|
| T12.2 | Conferir a matriz de testes e a finalização da Versão Beta | Alta | 03/12/2026 |

### COLUNA 5 – CONCLUÍDO

*Tarefas finalizadas.*

| ID | Atividade | Prioridade | Resultado |
|---|---|---|---|
| T01 | Etapa 01 – Configuração do ambiente Python e VS Code | Alta | Concluída |
| T02 | Etapa 02 – Elaboração dos requisitos do sistema | Alta | Concluída |
| T03 | Etapa 03 – Organização inicial do projeto | Alta | Concluída |
| T04 | Etapa 04 – Arquitetura e defesa técnica do Python | Alta | Concluída |
| T05 | Etapa 05 – Clean Code e boas práticas PEP 8 | Alta | Concluída |
| T06 | Etapa 06 – Gerenciador de Demandas e operações CRUD | Alta | Concluída |
| T07 | Etapa 07 – Modularização com utils.py | Alta | Concluída |
| T08 | Etapa 08 – Integrações com APIs externas | Alta | Implementada |
| T09 | Etapa 09 – Continuidade do desenvolvimento do sistema | Alta | Conforme atividades realizadas |
| T10 | Etapa 10 – Repriorização e gestão de conflitos | Alta | Concluída |
| T11 | Etapa 11 – Sprint 1: Integração Total e Versão Alpha | Alta | Concluída |
| T12 | Etapa 12 – Sprint 2: Plano de Testes e correção de falhas | Alta | Testes registrados e correções realizadas |
| T12.3 | Correção da validação de status inválido | Alta | Concluída |
| T12.4 | Execução do menu principal integrado | Alta | Concluída |

## 3. HISTÓRICO DAS ENTREGAS

### Etapa 10 – Repriorização e Gestão de Conflitos

- Inclusão do campo `valor_estimado_brl`.
- Conversão automática do valor estimado para dólar.
- Implementação do filtro por prioridade.
- Negociação simulada e documentada em `ATA_REPRIORIZACAO.md`.
- Prazo final mantido em 08/12/2026.

### Etapa 11 – Sprint 1: Versão Alpha

- Integração dos módulos `main.py`, `gerenciador_demandas.py`, `utils.py` e `integracoes_api.py`.
- Integração das funcionalidades do sistema.
- Inclusão do valor estimado em reais e conversão para dólar.
- Implementação do filtro por prioridade.
- Execução do menu principal.

### Etapa 12 – Sprint 2: Versão Beta

- Elaboração da matriz de testes no arquivo `TESTES.md`.
- Registro dos cenários de teste.
- Testes de cadastro, listagem, busca, atualização e exclusão.
- Teste do filtro por prioridade.
- Testes das integrações externas.
- Correção da validação de status.
- Teste de rejeição de status inválido.
- Teste de aceitação de status válido.

**Pendência de encerramento:** registrar e confirmar formalmente o Code Freeze no `TESTES.md`.

## 4. OBSERVAÇÕES

As integrações externas dependem de conexão com a internet e resolução DNS. Eventuais falhas de conectividade devem ser registradas separadamente das falhas do código.

As atividades concluídas não precisam ser executadas novamente, salvo quando houver necessidade de correção ou validação.

## 5. CONTROLE DE ATUALIZAÇÃO

**Arquivo:** KANBAN.md  
**Projeto:** TechFlow Core  
**Responsável:** Ana Beatriz  
**Versão:** 1.1  
**Data de atualização:** 03/12/2026  
**Situação:** Em fase de finalização da Sprint 2 e preparação da Versão Beta.

**Prazo final do projeto:** 08/12/2026.