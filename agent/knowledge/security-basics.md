# Fundamentos de segurança para a mentoria

Uma **vulnerabilidade** é uma fraqueza, como misturar entrada do usuário com instruções SQL. Uma **ameaça** é uma circunstância ou ação capaz de causar dano. O **risco** combina a chance de o dano ocorrer com sua consequência para o ativo. Um alerta ainda precisa de confirmação.

## O que proteger

- Confidencialidade impede a leitura indevida de dados, como o histórico de um cliente.
- Integridade preserva a exatidão dos registros, como o status de uma devolução.
- Disponibilidade mantém o serviço acessível quando o usuário precisa dele.

## Matriz didática

Avalie o impacto como baixo quando o efeito é local e reversível, médio quando afeta parte do serviço ou alto quando envolve exposição relevante, perda grave ou indisponibilidade crítica. Para probabilidade baixa, procure alcance restrito e controles verificados. A média requer uma condição plausível ainda limitada. A alta pressupõe exposição e ausência comprovada de uma barreira relevante. Sem dados suficientes, registre “indeterminada” e pergunte. Esta matriz não calcula CVSS.

| Impacto / probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Alta |

Compare o mesmo cenário nas duas avaliações. Se a falha foi corrigida no trecho revisado, registre “mitigada no trecho” e avalie separadamente outros riscos.

## Boas práticas

Separe a instrução SQL dos valores com parâmetros do driver. Em SQLite, o marcador ? representa um valor. Nomes de tabelas e colunas devem vir de escolhas permitidas pelo programa. Validação de formato complementa esse controle. Restrinja privilégios, use hashes de senha com sal e custo apropriado, atualize dependências e mantenha segredos fora do repositório. Evite registrar senhas e prefira mensagens de erro genéricas.

SQL Injection corresponde a CWE-89. A técnica MITRE ATT&CK T1190 pode ser pertinente quando alguém explora uma aplicação acessível publicamente para obter acesso inicial. Uma consulta local não comprova essa técnica.
