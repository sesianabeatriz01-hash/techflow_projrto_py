# TECHFLOW CORE
## Sistema de Gerenciamento de Demandas

**Versão:** 1.0 – Alpha/Beta  
**Responsável:** Ana Beatriz  
**Linguagem:** Python 3.13.14  
**Interface:** Console (CLI)

---

## 1. Descrição do Projeto

O TechFlow Core é um sistema desenvolvido em Python para gerenciamento de demandas, permitindo cadastrar, consultar, listar, atualizar e excluir registros.

O projeto foi desenvolvido com foco na organização das atividades, facilidade de utilização, modularização do código e integração com serviços externos.

O sistema também permite filtrar demandas por prioridade, consultar informações de CEP e consultar a cotação do dólar.

## 2. Objetivos

- Organizar e gerenciar demandas.
- Facilitar o acompanhamento de prioridades e status.
- Permitir consultas de endereço por CEP.
- Consultar a cotação do dólar.
- Aplicar boas práticas de programação e organização de código.

## 3. Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| Cadastro | Registrar novas demandas |
| Listagem | Exibir todas as demandas |
| Busca | Localizar uma demanda pelo ID |
| Atualização | Alterar o status de uma demanda |
| Exclusão | Remover uma demanda |
| Filtro | Filtrar demandas por prioridade |
| Conversão | Consultar valor estimado em dólar |
| ViaCEP | Consultar endereço pelo CEP |
| Cotação | Consultar cotação do dólar |

## 4. Estrutura de Arquivos

```text
techflow_core/
│
├── main.py
├── gerenciador_demandas.py
├── utils.py
├── integracoes_api.py
├── test_integracoes_api.py
├── TESTES.md
├── REQUISITOS.md
├── KANBAN.md
├── PARECER_TECNICO.md
├── ATA_REPRIORIZACAO.md
└── README.md
```

### Descrição dos módulos

- **main.py:** inicia o sistema e chama o menu principal.
- **gerenciador_demandas.py:** contém o gerenciamento das demandas e suas funcionalidades.
- **utils.py:** reúne funções auxiliares, validações e formatação.
- **integracoes_api.py:** realiza consultas externas utilizando APIs.
- **test_integracoes_api.py:** contém testes relacionados às integrações.

## 5. Requisitos Atendidos

O projeto contempla os seguintes requisitos funcionais:

- Cadastrar demandas.
- Listar demandas cadastradas.
- Buscar demandas pelo identificador.
- Atualizar o status das demandas.
- Excluir demandas.
- Consultar CEP.
- Consultar cotação do dólar.
- Converter valor estimado em reais para dólar.
- Filtrar demandas por prioridade.

Também foram aplicadas boas práticas de desenvolvimento:

- Organização modular.
- Utilização de nomes padronizados.
- Validação de entradas.
- Tratamento de erros.
- Documentação de funções.
- Separação de responsabilidades.

## 6. Tecnologias Utilizadas

- Python 3.13.14.
- Visual Studio Code.
- Bibliotecas padrão `urllib.request` e `json`.
- API ViaCEP.
- API AwesomeAPI.

## 7. Instruções de Execução

### Pré-requisitos

- Python instalado.
- Visual Studio Code instalado.
- Pasta do projeto aberta no VS Code.

### Executar o sistema

1. Abra a pasta `techflow_core` no VS Code.
2. Abra o terminal integrado.
3. Verifique se está na pasta do projeto.
4. Execute:

```bash
python main.py
```

5. O menu principal será exibido no terminal.
6. Escolha a opção desejada e siga as instruções apresentadas.

### Executar os testes das integrações

```bash
python -m unittest test_integracoes_api.py
```

## 8. Segurança e Tratamento de Erros

O sistema utiliza validações para reduzir erros de entrada, como campos vazios, identificadores inválidos e status não permitidos.

As consultas externas utilizam tratamento de exceções para lidar com problemas de conexão e respostas das APIs.

O projeto não utiliza banco de dados nesta versão. As demandas ficam armazenadas em memória e são perdidas quando o programa é encerrado.

## 9. Testes e Validação

Os testes funcionais estão documentados no arquivo `TESTES.md`.

O desenvolvimento também contou com correções de validação, testes das funcionalidades principais e verificação da execução pelo menu integrado.

## 10. Considerações Finais

O TechFlow Core demonstra a aplicação dos conceitos fundamentais de desenvolvimento em Python, incluindo modularização, operações CRUD, validações, integração com APIs e testes funcionais.

O projeto foi desenvolvido em etapas, seguindo uma organização de atividades baseada em Kanban e entregas incrementais.

---

**Projeto:** TechFlow Core  
**Responsável:** Ana Beatriz  
**Versão:** 1.0  
**Prazo previsto de entrega:** 08/12/2026