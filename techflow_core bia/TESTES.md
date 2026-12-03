# TECHFLOW CORE
# ETAPA 12 – SPRINT 2
## PLANO DE TESTES FUNCIONAIS, BUGFIX E VERSÃO BETA

**Responsável:** Ana Beatriz  
**Versão:** 1.0  
**Data:** 03/12/2026

### 1. Objetivo

Validar as funcionalidades principais do TechFlow Core, verificar o comportamento do sistema diante de entradas inválidas, testar as integrações com APIs externas e identificar possíveis falhas.

### 2. Matriz de testes funcionais

| ID | Caso de teste | Resultado obtido | Status |
|---|---|---|---|
| T01 | Cadastrar demanda válida (ID 33) | Demanda cadastrada com sucesso. Conversão em dólar ficou pendente devido à indisponibilidade inicial da API. | APROVADO |
| T02 | Validar campos obrigatórios | Sistema rejeitou ID vazio e título vazio. | APROVADO |
| T03 | Listar demandas | Exibiu corretamente as demandas cadastradas, IDs 33 e 35. | APROVADO |
| T04 | Buscar demanda existente | Encontrou corretamente a demanda ID 33. | APROVADO |
| T05 | Buscar demanda inexistente | Informou que a demanda não foi encontrada para o ID 999. | APROVADO |
| T06 | Atualizar status | Exibiu mensagem de atualização realizada para a demanda 33. | APROVADO COM OBSERVAÇÃO |
| T07 | Filtrar por prioridade | Exibiu corretamente as demandas com prioridade Alta. | APROVADO |
| T08 | Excluir demanda | Excluiu corretamente a demanda ID 35. | APROVADO |
| T09 | Consultar CEP | Consulta integrada retornou endereço completo do CEP 01001000. | APROVADO |
| T10 | Consultar cotação do dólar | Consulta integrada retornou cotação de R$ 5,6423. | APROVADO |

### 3. Testes adicionais

- Teste de conexão direta com o ViaCEP: aprovado.
- Teste da função `consultar_cep()`: aprovado.
- Teste da consulta de CEP pelo gerenciador: aprovado.
- Teste da consulta da cotação pelo gerenciador: aprovado.
- Teste de cadastro e busca na mesma execução: aprovado com a demanda ID 40.

### 4. Observações e correções

Durante os testes iniciais, as consultas às APIs apresentaram mensagens de indisponibilidade.

Posteriormente, foram realizados testes diretos e integrados, que confirmaram o funcionamento da consulta de CEP e da cotação do dólar.

O sistema utiliza armazenamento em memória. Portanto, as demandas cadastradas são perdidas quando o programa é encerrado.

O teste de atualização utilizou o status `4`. A aplicação aceitou o valor, mas ainda não foi validado se esse formato corresponde a um status previsto nas regras do projeto.

### 5. Resultado geral

Os dez casos de teste foram executados. As funcionalidades de cadastro, listagem, busca, atualização, exclusão, filtragem e integração com APIs apresentaram os resultados descritos na matriz.

A atualização de status permanece com uma observação de validação.

### 6. Code Freeze

**Situação: PENDENTE DE VALIDAÇÃO FINAL.**

A versão Beta ainda precisa da conferência das regras de status e da revisão final do código antes do congelamento definitivo.

Após a validação, não deverão ser realizadas novas alterações funcionais sem abertura de uma nova etapa de correção.

### 7. Conclusão

O TechFlow Core apresentou funcionamento satisfatório nos testes realizados. As funcionalidades principais foram exercitadas e as integrações externas foram verificadas com sucesso.

A etapa de homologação será concluída após a validação da regra de atualização de status e a declaração formal do Code Freeze.