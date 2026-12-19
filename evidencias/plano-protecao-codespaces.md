Evidência 3 — Plano de proteção do Codespaces
Objetivo

Verificar se o agente consegue elaborar um plano de proteção para um ambiente de desenvolvimento.

Escopo

Projeto DIO-Agent-Cybersecurity-Mentor no GitHub Codespaces.

Resultado

O agente identificou riscos no código, dados, repositório, conta GitHub e configurações do Codespaces.

Priorização
P0: riscos críticos.
P1: melhorias importantes.
P2: melhorias complementares.
Evidência da execução

## pergunta ao hermes

Quero proteger meu código, minha aplicação e os dados do ambiente Codespaces.
Atualmente, meu app.py é apenas um programa CLI em Python com SQLite. Ainda não tenho Flask, Node ou servidor web.
O repositório é meu e estou desenvolvendo pelo GitHub Codespaces. Não quero compartilhar nenhum segredo ou credencial.
Quero começar com revisão de código e configurações de segurança. Pode elaborar um plano de verificação, mas não execute comandos nem altere arquivos sem me perguntar antes.

## resposta do hermes

☤ Hermes
Perfeito. Escopo confirmado: código, dados do ambiente Codespaces e configurações de segurança. Eu só vejo o workspace do repositório; não tenho acesso à
sua conta GitHub nem ao painel do Codespace. As configurações precisam ser conferidas por você, ou com autorização explícita para eu tentar acessar. Não
executei nada e não alterei arquivos.

Critério de conclusão: nenhum segredo commitado; nenhuma porta pública sem necessidade; aplicação sem injeção de SQL; dados de teste, não reais; conta
GitHub protegida; Codespace encerrado quando não em uso.

1. Revisão de código, em ordem de prioridade
- app.py, linhas 8 a 14: injeção de SQL confirmada. Se o app continuar CLI, o risco imediato é menor porque exige acesso local ou quem chama o programa.
  Mas se houver previsão de interface web, corrija antes. A correção central é consulta parametrizada; buscar o usuário e verificar a senha na aplicação
  com hash, como bcrypt ou argon2, não dentro do SQL. A mensagem genérica de erro já está adequada.
- Senha: descubra como o laboratorio.db guarda a senha, sem dump de valores. Se estiver em texto puro, planeje migração para hash. Não presuma que está
  protegida.
- Entrada: input() exibe a senha na tela. Considere getpass. Não logar senha nem incluí-la em mensagens de erro.
- Recursos: a conexão é fechada só no caminho normal. Se a query falhar, ela não é fechada. Prever finally ou contexto, e tratar erro sem vazar detalhes
  internos.
- SELECT *: selecionar apenas as colunas necessárias. Isso reduz exposição se o resultado for usado depois.
- Validação: limite de tamanho ou formato é defesa extra, não substitui a parametrização.
- Dependências: o app usa apenas a biblioteca padrão. Se você adicionar pacotes, fixe versões, revise a origem e evite scripts de instalação não
  confiáveis.
- Segredos no código: procure chaves, tokens e senhas. Não exiba valores. Se encontrar, trate como exposto e rotacione.

2. Dados e repositório
- Verifique se laboratorio.db existe e se é rastreado pelo git. Se contiver usuários ou dados, não commite; adicione ao .gitignore, com sua autorização,
  e decida o que fazer com o arquivo.
- Confira permissões do arquivo e do diretório. Use dados fictícios no Codespace. Não compartilhe o link do Codespace.
- O repositório é público ou privado? Se público, assuma que o código e o histórico são públicos. Revise o histórico em busca de segredos, não só o
  arquivo atual.
- O Codespace não deve ser tratado como backup. A persistência depende do tipo de armazenamento e do período de retenção. Defina backup do código e, se
  houver dados, um plano seguro.
- Se houver segredo exposto, rotacione. Remover do histórico é mais complexo e deve ser planejado; não é só apagar o arquivo.

3. Codespaces e GitHub, no painel e não no repositório
- Visibilidade de portas: mantenha privada, para você ou para a organização. Evite a opção pública. Se uma porta pública for realmente necessária, trate
  como exposição pública, coloque autenticação e HTTPS, e reavalie o risco. Não encaminhe portas desnecessárias e encerre o encaminhamento quando não
  usar.
- Codespace: pare quando terminar, ajuste o timeout de inatividade e exclua cópias antigas. Não compartilhe o link do Codespace. Um link de porta pública
  deve ser tratado como segredo.
- Dev container: se houver .devcontainer, Dockerfile ou scripts de criação, revise imagem e versão, comandos de instalação, recursos privilegiados e
  montagens. Não execute código não confiável. Se não houver, registre esse fato.
- Conta GitHub: ative 2FA ou passkey, revise chaves SSH, tokens e sessões, e revogue itens desconhecidos. Se for conta de organização, confira políticas
  e logs de auditoria.
- Repositório: ative secret scanning e push protection, se disponíveis no seu plano, além de Dependabot, branch protection e permissões de Actions, se
  houver workflows. Revisão de código ajuda a pegar segredo e configuração ruim.
- Codespaces secrets: confira nomes e escopo, não valores. Garanta que o aplicativo não imprima esses dados, use o mínimo necessário e rotacione se
  houver dúvida.

4. Verificação de risco baixo, em ordem
- Comece por leitura: arquivos rastreados, .gitignore, app.py, devcontainer e workflows. Nenhuma escrita.
- Veja o schema do banco sem selecionar senhas e verifique se há dados reais. Se houver, pare e me avise.
- Teste o app com banco de teste e dados fictícios: login válido, senha inválida e entrada com apóstrofo, sem explorar dados reais. Se quiser testar o
  bypass, faça em cópia, com usuário fictício, e só depois de definir escopo.
- Prefira conferir a visibilidade da porta nas configurações a fazer varredura externa. Varredura pode gerar logs e não é necessária para este caso. Se
  fizer, apenas no seu Codespace ou URL, com escopo e janela definidos.
- Depois de qualquer correção, repita os testes, confirme que nenhuma porta está pública, que o banco não está no git e que a verificação de segredos
  está limpa.

5. Prioridade
- P0: não expor porta publicamente sem necessidade; não commitar banco com dados ou segredos; corrigir a injeção antes de qualquer exposição web;
  proteger a conta GitHub.
- P1: hash de senhas, getpass, fechar conexão em erro, .gitignore e revisão do dev container.
- P2: automação de verificações, Dependabot, backup e monitoramento.

Não alterei nada. Quer que eu detalhe a etapa 1 com comandos somente leitura para você rodar, ou prefere começar pela revisão de app.py e do status do
repositório?