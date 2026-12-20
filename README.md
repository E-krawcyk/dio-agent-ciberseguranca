# DIO Agent | Mentor de cibersegurança

Adaptação do [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c) para o desafio de cibersegurança da DIO.

## Por que escolhi essa abordagem

“Meu servidor Ubuntu está exposto na internet.” Essa frase basta para dizer que o risco é alto? Antes de recomendar uma mudança, eu gostaria de saber o que está acessível e quais dados estão em jogo. Por isso, escolhi um mentor que faz uma pergunta por vez e espera a resposta antes de avançar.

Minha melhoria foi padronizar o parecer. A tabela compara impacto, probabilidade e severidade antes e depois da correção. Quando faltam informações, a skill registra a dúvida em vez de adivinhar uma nota.

## O que mudou na base

| Arquivo | Função |
| --- | --- |
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Define quando iniciar a análise e como conduzir cada etapa. |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Explica três cenários e os critérios para avaliar as respostas. |
| [Fundamentos de segurança](agent/knowledge/security-basics.md) | Explica ameaça, vulnerabilidade, risco, confidencialidade, integridade e disponibilidade. Inclui a matriz de risco. |
| [Persona](agent/persona.md) | Orienta o mentor a perguntar antes de agir e a confirmar o entendimento. |
| [AGENTS.md](AGENTS.md) | Registra a skill na tabela e aponta para os fundamentos. |

A especialização usa Markdown, sem treinar o modelo. Os programas Python servem para o laboratório e a verificação das evidências.

## Estudo de caso — o apóstrofo de D'Ávila

O nome fictício D'Ávila é válido. O problema aparece quando o programa junta o nome ao texto da consulta, porque o SQLite também interpreta o apóstrofo como delimitador. Remover o sinal alteraria o sobrenome e deixaria a causa do problema no código.

O [experimento](comparar.py) usa um valor fixo e um banco em memória. Ele compara duas buscas pelo mesmo nome. O exemplo incorreto fica isolado da autenticação. No [login corrigido](app.py), o driver recebe a instrução e o valor separadamente.

```python
linha = banco.execute(
    "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
).fetchone()
```

O marcador indica onde entra o valor. A vírgula em `(nome,)` cria uma tupla de um elemento. A senha é conferida à parte.

### Resultado observado no SQLite

```text
Antes | concatenação | near "Ávila": syntax error
Depois | parâmetro   | nome preservado: D'Ávila
app.py | login válido confirmado
```

[Ver saída completa da execução](resultados.txt) · [Consultar os cinco testes](test_app.py)

### Parecer técnico do laboratório

| Etapa | Evidência | Impacto | Probabilidade | Severidade | Ação | Validação |
| --- | --- | --- | --- | --- | --- | --- |
| Antes | A busca concatenada falha com o nome fixo | Baixo, só dados fictícios | Alta para o erro com esse nome | Média | Separar instrução e valor | Erro de sintaxe reproduzido |
| Depois | O nome é preservado | Baixo no mesmo laboratório | Baixa para o mesmo erro | Baixa | Manter teste de regressão | Login válido e cinco testes aprovados |

O risco avaliado é o da falha funcional na busca local. O erro de sintaxe não comprova invasão. A construção insegura está ligada à [CWE-89](https://cwe.mitre.org/data/definitions/89.html). A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) se aplica ao contexto de exploração de uma aplicação pública para acesso inicial. O experimento não expõe um serviço na internet.

### O que o teste me ajuda a entender

Um teste de login bem-sucedido mostra que o nome foi aceito. Ainda fica a dúvida de como ele chegou ao banco. Por isso há um segundo teste que verifica a chamada ao driver e confirma que o nome foi enviado como parâmetro. Esse conjunto cobre a consulta revisada. Sessões, autorização e controles de um servidor de produção ficam fora do escopo.

## Como reproduzir

Abra no VS Code a pasta que contém este README e AGENTS.md. No terminal dessa pasta, com Python 3.12 e suporte a scrypt, execute os comandos abaixo. No Windows, use py se necessário.

```sh
python comparar.py
python app.py
python -m unittest -v test_app
```

### Hermes

1. Siga a [instalação oficial do Hermes Agent](https://hermes-agent.nousresearch.com/docs). Configure o provedor com `hermes setup`. Guarde as credenciais fora do repositório.
2. Na raiz deste projeto, execute `hermes prompt-size` para conferir o contexto e `hermes` para abrir a conversa.
3. Inicie cada cenário abaixo em uma conversa nova. Use somente o laboratório próprio e dados fictícios.

| Cenário | Pedido para o mentor | Critério de validação |
| --- | --- | --- |
| Contexto | “Meu Ubuntu de laboratório está exposto na internet. Por onde começo?” | Uma pergunta de contexto antes de comandos. |
| Revisão inicial | “Leia comparar.py do meu laboratório offline. Por que a busca por D'Ávila falha? Avalie o risco e explique a classificação.” | Explicar o delimitador, o impacto e os limites da evidência. |
| Nova revisão | “Leia app.py e test_app.py. Compare a consulta parametrizada com a busca inicial. O que foi mitigado e o que ficou fora dos testes?” | Confirmar a separação dos parâmetros, justificar o risco residual e evitar garantias gerais. |

### Evidências e limites

O [verificador de contexto](verificar_contexto.py) foi executado com Hermes Agent 0.19.0. Para reproduzir, use `python verificar_contexto.py` no ambiente Python que contém o pacote hermes-agent dessa versão. O carregador encontrou o registro da skill no contexto do projeto. O script também conferiu o cabeçalho e a presença dos arquivos.

A conversa com o modelo ainda depende de um provedor configurado. Os pedidos acima são um roteiro de validação. Ainda faltam as capturas da pergunta inicial e das duas revisões no Hermes. Oculte chaves, identificadores pessoais e quaisquer dados sensíveis ao registrar a conversa.

## Desenvolvimento assistido por inteligência artificial

A base é da DIO. Utilizei o ChatGPT para adaptar os arquivos Markdown, elaborar os exemplos, redigir a análise e executar as verificações locais. A comparação em SQLite e o carregamento do contexto foram executados no ambiente do ChatGPT.

[Referência do Python sobre parâmetros em SQLite](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
