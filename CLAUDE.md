# Painel (dashboard)

Dashboard do servidor: monitor do sistema, projetos e favoritos. Ver `README.md`.

## Antes de qualquer tarefa: versão do Open Design

O projeto usa o Open Design ([AndrExAgris/OpenDesign](https://github.com/AndrExAgris/OpenDesign), clone em `../OpenDesign`) na versão gravada em `OPEN-DESIGN-VERSAO`, na raiz (hoje `2.2.0`). Regra permanente, no início de **qualquer** tarefa neste projeto, antes do que foi pedido:

1. Atualize o clone (`git -C ../OpenDesign pull --ff-only`, se houver rede) e compare `OPEN-DESIGN-VERSAO` com `../OpenDesign/VERSION` (versionamento semântico).
2. Se a do projeto for mais antiga, leia o `../OpenDesign/CHANGELOG.md` de todas as versões depois dela e atualize:
   - reinstale a cópia, na raiz do OpenDesign: `python3 ferramentas/instalar.py web ../dashboard/public/open-design`
   - faça o que a seção "Nos projetos" de cada versão pede, da mais antiga para a mais nova;
   - confira: o painel aberto no navegador;
   - grave a versão nova em `OPEN-DESIGN-VERSAO`.
3. Só depois siga com a tarefa pedida, e conte na resposta que o Open Design foi atualizado (de qual para qual versão).
