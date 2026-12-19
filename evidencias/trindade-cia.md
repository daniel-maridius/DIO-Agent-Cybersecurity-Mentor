Evidência 2 — Tríade CIA
Objetivo

Verificar se o Hermes consulta a base de conhecimento de segurança.

Arquivo consultado

agent/knowledge/security-basics.md

Seção

Tríade CIA: Confidencialidade, Integridade e Disponibilidade.

Resultado

O agente explicou os três princípios e relacionou cada um ao código app.py.

Evidência da execução

## pergunta ao hermes

Utilizando sua base de conhecimento security-basics.md,
explique a tríade CIA da segurança da informação.

Dê um exemplo de cada princípio relacionado
ao nosso laboratório app.py.

Não altere nenhum arquivo.


## resposta do hermes

Base usada: agent/knowledge/security-basics.md, seção 4, Tríade CIA.

A tríade CIA resume três garantias que um sistema deve prover:

Confidencialidade: apenas pessoas autorizadas acessam a informação.
Integridade: os dados não são alterados indevidamente.
Disponibilidade: os sistemas e as informações estão disponíveis quando quem tem direito precisa.

Exemplos no nosso laboratório app.py:

Confidencialidade
O banco guarda usuarios e senhas. Se a senha estiver em texto puro, quem acessar o arquivo laboratorio.db ou obter dados por injeção de SQL lê
credenciais reais. No script, há alguns pontos positivos: ele não imprime a senha nem a linha retornada, apenas verdadeiro ou falso, e a mensagem de erro
é genérica, sem revelar se o usuário ou a senha errou. Ainda assim, há fragilidades: a senha digitada aparece na tela porque input() não oculta a
entrada, e o correto seria usar getpass. Além disso, a query usa SELECT *, ou seja, busca todas as colunas, mesmo que só a existência da linha seja
usada. Se essa função fosse reaproveitada em uma interface que exibe dados, a confidencialidade quebraria. A injeção também permite acessar contas sem
autorização, o que é uma quebra de confidencialidade do acesso, não apenas de senha.

Integridade
Aqui a integridade está ligada à decisão de autenticação. O sistema decide se a pessoa é quem diz ser com base no resultado da query. Com injeção, é
possível fazer a query retornar uma linha para uma pessoa não autenticada, ou para um usuário que não é o informado, e o código aceita o login. A
integridade da decisão é comprometida: o sistema passa a confiar em um resultado que não reflete a realidade. Vale um detalhe importante: nesta query
específica, o comando é SELECT, então não há alteração direta de dados por essa instrução. Não consigo afirmar que o ataque modify registros aqui. Se o
mesmo padrão de concatenação fosse usado em uma query de escrita, a integridade dos dados seria afetada diretamente. Também não há hash de senha no
código; a comparação direta sugere que a senha pode estar guardada sem proteção, mas isso é hipótese, porque não vemos o schema do banco.

Disponibilidade
O login depende do arquivo laboratorio.db e do SQLite. Se o arquivo for apagado, corrompido ou ficar inacessível, ninguém consegue entrar: o serviço fica
indisponível para os usuários. No repositório, o laboratorio.db não está na raiz. Se o script for executado sem ele, o SQLite pode criar um banco vazio e
a query falhar por tabela inexistente, travando o funcionamento do laboratório. Há também um problema secundário: a conexão não é fechada se a query
falhar, e não há tratamento de erro. Em um script de terminal, isso gera uma exceção; em um serviço, conexões abertas e falhas tratadas de forma pobre
podem degradar os recursos. Se o login fosse exposto e não houvesse limite de tentativas, muitos acessos poderiam sobrecarregar o sistema; no uso local,
esse risco é menor.

Resumo: a mesma vulnerabilidade, a injeção de SQL, pode afetar os três princípios, mas com pesos diferentes. O impacto principal é confidencialidade e
controle de acesso; a integridade da decisão de login também é comprometida; a disponibilidade fica mais direta se o código for exposto ou se o banco
deixar de estar disponível. Os três princípios são independentes na teoria, mas uma falha pode violar mais de um ao mesmo tempo.