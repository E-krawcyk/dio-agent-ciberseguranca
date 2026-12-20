# DIO Agent | Mentor de cibersegurança

Projeto de curso adaptado do [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). A proposta é praticar a análise de risco com uma pergunta por vez. Escolhi comparar o risco antes e depois de uma correção porque uma mudança no código pode reduzir a probabilidade de um incidente sem mudar o impacto que ele teria.

## Como rodar

1. Extraia o ZIP. Abra no VS Code a pasta que contém este README e o arquivo AGENTS.md.
2. Instale o [Hermes Agent](https://hermes-agent.nousresearch.com/docs) conforme a documentação do seu sistema. No primeiro uso configure o modelo com `hermes setup`. Não coloque credenciais no projeto.
3. No terminal dessa pasta, execute `hermes`. Para conferir o carregamento do contexto sem conversar com o modelo, use `hermes prompt-size`.
4. Comece com a pergunta “Meu servidor Ubuntu de laboratório está exposto na internet. Por onde começo?”. Confira se o agente pede contexto antes de propor comandos. Em uma nova conversa, apresente o caso do login descrito abaixo.

## Arquivos da especialização

| Skill | Quando usar | Guia |
| --- | --- | --- |
| [vulnerability-analysis](skills/vulnerability-analysis/SKILL.md) | Revisão defensiva em laboratório próprio | [Cenários e critérios](skills/vulnerability-analysis/README.md) |

- [AGENTS.md](AGENTS.md) registra o gatilho na tabela de skills e aponta para o conhecimento.
- [Persona](agent/persona.md) orienta o mentor a pedir contexto e verificar entendimento.
- [Fundamentos](agent/knowledge/security-basics.md) reúnem exemplos, tríade de segurança e a matriz de severidade.
- [Login SQLite](app.py), [testes](test_app.py) e [saída real](resultados.txt) demonstram a consulta parametrizada. A especialização do agente usa apenas Markdown. Os arquivos Python são o material de laboratório.

## Caso de estudo | Login

O cenário inicial do curso descreve um login que concatena texto recebido à instrução SQL. Essa mistura permite que o banco interprete dados como parte da consulta. A versão inicial foi analisada conceitualmente. O único código executável incluído é a versão corrigida.

No exemplo, o nome fictício D'Ávila contém um apóstrofo legítimo. Remover esse caractere mudaria o nome. O método execute recebe a consulta com o marcador ? e o nome em uma tupla separada. A senha é verificada à parte. O banco existe apenas em memória.

| Etapa | Evidência | Impacto | Probabilidade | Severidade | Ação | Validação |
| --- | --- | --- | --- | --- | --- | --- |
| Antes, hipótese do curso | Concatenação descrita no enunciado | Baixo no laboratório fictício | Indeterminada sem versão inicial executada | Indeterminada | Separar instrução e valores | Revisar o ponto de consulta |
| Depois, laboratório | Parâmetro separado no SELECT | Baixo no mesmo cenário | Baixa para essa via | Baixa | Manter o teste de regressão | Cinco testes passaram |

A fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html). [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) descreve exploração de aplicação pública para acesso inicial. O laboratório local não demonstra esse comportamento.

Com Python 3.12 e suporte a scrypt, execute na raiz do projeto (no Windows, use py se necessário).

```sh
python app.py
python -m unittest -v test_app
```

O teste com apóstrofo verifica um nome válido. Outro teste confere como a consulta e seus parâmetros chegam ao driver. Os testes não avaliam todas as possíveis falhas de autenticação. O exemplo é local e não oferece serviço web, sessões ou controles de produção. [Referência do SQLite em Python](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries).

## Validação pendente no Hermes

O carregador de contexto do Hermes encontrou o registro da skill. Sem provedor de modelo configurado, não foi possível validar a conversa ou obter prints do agente. Os exemplos abaixo são pedidos para teste.

- “O cenário inicial do curso usa concatenação no login. Explique o risco e quais informações faltam para avaliar a severidade.”
- “Leia meu app.py local com dados fictícios. Compare o uso de parâmetros com a hipótese anterior e indique quais limitações continuam presentes.”
- Registre a pergunta de contexto sobre o Ubuntu e os dois pareceres. Oculte chaves e identificadores privados nos prints.

## Créditos e uso de IA

A DIO criou a base do agente. O ChatGPT adaptou os arquivos Markdown, escreveu o laboratório e executou os testes locais. Os resultados do Python e a leitura de contexto estão separados da avaliação conversacional pendente.
