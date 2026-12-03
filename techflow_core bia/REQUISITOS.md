# TECHFLOW CORE
## DOCUMENTO DE ENGENHARIA DE REQUISITOS

**Nome do projeto:** TechFlow Core  
**Arquivo:** REQUISITOS.md  
**Versão:** 1.0  
**Status:** Revisado pela Inteligência Artificial  
**Linguagem de desenvolvimento:** Python 3.13.14  
**Tipo de aplicação:** Sistema de gerenciamento de demandas em modo Console (CLI).

---

## 1. INTRODUÇÃO

O TechFlow Core é um projeto de software desenvolvido em Python, com o objetivo de oferecer uma solução para o gerenciamento de demandas de maneira simples, organizada e eficiente.

O sistema permitirá que o usuário realize operações de cadastro, consulta, pesquisa, atualização e exclusão de demandas, além de consultar informações de endereço por meio do CEP e obter cotações de moedas utilizando serviços externos.

Este documento estabelece os requisitos funcionais e não funcionais que orientarão o desenvolvimento do sistema, definindo suas funcionalidades, regras e padrões de qualidade.

## 2. OBJETIVO DO SISTEMA

Desenvolver uma aplicação em Python que facilite o gerenciamento de demandas, garantindo organização das informações, facilidade de utilização, integridade dos dados e eficiência nas operações.

## 3. REQUISITOS FUNCIONAIS (RF)

Os requisitos funcionais descrevem as operações e funcionalidades que o sistema deverá executar.

### RF01 – Cadastrar demanda

O sistema deverá permitir que o usuário cadastre novas demandas, informando os seguintes dados:

- Título da demanda;
- Descrição;
- Nome do responsável;
- Data de cadastro;
- Status da demanda.

**Critério de aceitação:** O sistema deverá validar os campos obrigatórios e confirmar o cadastro quando as informações forem válidas.

### RF02 – Listar demandas

O sistema deverá apresentar todas as demandas cadastradas, exibindo suas principais informações de forma organizada.

**Critério de aceitação:** Ao selecionar a opção de listagem, o sistema deverá apresentar os registros disponíveis ou informar que não existem demandas cadastradas.

### RF03 – Buscar demanda

O sistema deverá permitir que o usuário pesquise uma demanda específica utilizando seu identificador ou título.

**Critério de aceitação:** O sistema deverá apresentar os dados da demanda encontrada ou informar quando nenhum registro corresponder à pesquisa.

### RF04 – Atualizar status da demanda

O sistema deverá permitir a alteração do status de uma demanda cadastrada.

Os status disponíveis serão:

- Pendente;
- Em andamento;
- Concluída.

**Critério de aceitação:** O sistema deverá verificar se a demanda existe e se o novo status é válido antes de confirmar a atualização.

### RF05 – Excluir demanda

O sistema deverá permitir que o usuário exclua uma demanda cadastrada.

Antes da exclusão, deverá apresentar uma solicitação de confirmação para evitar remoções acidentais.

**Critério de aceitação:** A demanda somente deverá ser excluída após a confirmação do usuário. Caso a exclusão seja cancelada, os dados deverão permanecer disponíveis.

### RF06 – Consultar CEP

O sistema deverá permitir que o usuário informe um CEP para consultar informações de endereço por meio de uma API ou serviço externo.

As informações consultadas poderão incluir:

- CEP;
- Logradouro;
- Bairro;
- Cidade;
- Estado.

Critério de aceitação: O sistema deverá validar o formato do CEP, apresentar os dados retornados pelo serviço e informar quando o CEP for inválido, não encontrado ou quando ocorrer falha na consulta.

RF07 – Consultar cotação de moedas

O sistema deverá permitir que o usuário consulte a cotação de moedas utilizando um serviço externo de consulta financeira.

A consulta deverá apresentar, quando disponibilizados pelo serviço:

Moeda consultada;

Código da moeda;

Valor da cotação;

Data e horário da consulta.

Critério de aceitação: O sistema deverá apresentar os valores retornados pelo serviço externo ou informar quando não for possível realizar a consulta.

4. REQUISITOS NÃO FUNCIONAIS (RNF)

Os requisitos não funcionais definem os padrões de qualidade, segurança e desempenho que deverão ser respeitados durante o desenvolvimento e a utilização do sistema.

RNF01 – Segurança

O sistema deverá validar os dados informados pelo usuário, tratar entradas inválidas e evitar a exposição de informações sensíveis.

As consultas externas deverão utilizar conexões seguras sempre que suportadas pelo serviço utilizado.

Critério de aceitação: O sistema deverá rejeitar entradas inválidas e apresentar mensagens de erro sem expor informações técnicas sensíveis.

RNF02 – Integridade dos dados

O sistema deverá garantir a consistência das informações das demandas, evitando alterações indevidas e registros incompletos.

Cada demanda deverá possuir um identificador único para facilitar sua localização e gerenciamento.

Critério de aceitação: O sistema deverá preservar a identificação das demandas e validar os dados antes de realizar operações de cadastro, atualização ou exclusão.

RNF03 – Usabilidade

O sistema deverá possuir uma interface em modo texto (CLI), com menus organizados, opções identificadas e mensagens claras para orientar o usuário.

A navegação deverá ser simples e intuitiva, permitindo que pessoas com conhecimentos básicos de informática utilizem as funcionalidades.

Critério de aceitação: Todas as operações deverão apresentar instruções claras e informar o resultado de cada ação realizada.

RNF04 – Desempenho

O sistema deverá executar operações internas de cadastro, listagem, busca e atualização de maneira eficiente.

Como meta de desempenho, as operações internas deverão responder em até 2 segundos, considerando até 1.000 demandas cadastradas em condições normais de execução.

As consultas externas deverão possuir controle de tempo de espera para evitar que o sistema fique bloqueado indefinidamente.

Critério de aceitação: As operações internas deverão respeitar o tempo estabelecido nos testes de desempenho, e falhas em serviços externos deverão ser tratadas adequadamente.

RNF05 – Confiabilidade e disponibilidade

O sistema deverá tratar erros de execução, falhas de conexão e indisponibilidade dos serviços externos, evitando encerramentos inesperados.

As mensagens apresentadas deverão orientar o usuário sobre o problema ocorrido e, quando possível, permitir uma nova tentativa.

Critério de aceitação: O sistema deverá continuar funcionando após erros recuperáveis, sem comprometer os dados já registrados.

5. REGRAS DE NEGÓCIO (RN)

As regras de negócio estabelecem condições que deverão ser respeitadas durante a utilização do TechFlow Core.

RN01: Toda demanda deverá possuir um identificador único.

RN02: O título e a descrição da demanda deverão ser preenchidos.

RN03: Uma demanda deverá possuir um dos status permitidos: Pendente, Em andamento ou Concluída.

RN04: Somente demandas cadastradas poderão ser atualizadas ou excluídas.

RN05: A exclusão de uma demanda deverá exigir confirmação do usuário.

RN06: O CEP informado deverá possuir oito dígitos numéricos.

RN07: As cotações deverão apresentar os valores efetivamente retornados pelo serviço consultado.

6. ESCOPO DO PROJETO

O projeto TechFlow Core contempla:

Gerenciamento de demandas.

Cadastro e listagem de registros.

Pesquisa de demandas.

Atualização de status.

Exclusão de demandas.

Consulta de endereços por CEP.

Consulta de cotações de moedas.

As funcionalidades serão desenvolvidas utilizando Python, com execução inicial em ambiente Console/CLI.

7. CRITÉRIOS GERAIS DE ACEITAÇÃO

O projeto será considerado de acordo com os requisitos definidos quando:

Todas as funcionalidades RF01 a RF07 estiverem implementadas e testadas.

Os cinco requisitos não funcionais forem considerados durante o desenvolvimento.

As regras de negócio forem respeitadas.

As entradas inválidas forem tratadas corretamente.

As consultas externas apresentarem resultados ou mensagens adequadas em caso de falha.

O sistema executar sem erros que impeçam sua utilização.

8. CONCLUSÃO

A engenharia de requisitos é uma etapa fundamental para o desenvolvimento do TechFlow Core, pois permite definir antecipadamente as funcionalidades e os padrões de qualidade esperados.

Com a definição dos requisitos funcionais, requisitos não funcionais e regras de negócio, o projeto passa a ter um escopo documentado, facilitando o planejamento, a implementação e a realização dos testes.

9. VALIDAÇÃO PELA INTELIGÊNCIA ARTIFICIAL

O presente documento foi submetido à análise da Inteligência Artificial para revisão de estrutura, clareza e conformidade com os critérios estabelecidos na atividade.

Resultado da revisão: APROVADO.

O documento apresenta 7 requisitos funcionais, 5 requisitos não funcionais e 7 regras de negócio, contemplando as funcionalidades e os padrões técnicos solicitados para o projeto TechFlow Core.

Documento: REQUISITOS.md
Versão: 1.0
Situação: Revisado e aprovado quanto à documentação dos requisitos.