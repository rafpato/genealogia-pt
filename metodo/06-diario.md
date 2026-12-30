# 06 · Diário

Uma investigação genealógica não falha por falta de fontes. Falha porque, três semanas depois,
ninguém sabe o que já foi tentado. O diário é o instrumento que evita repetir trabalho — e é a
única coisa que sobrevive quando a conversa com o assistente se perde.

## A linha de registo

Uma linha por consulta. **Incluindo as que não deram nada.** Sobretudo as que não deram nada.

```
2026-12-29 | oleiros | batismos 1900 | PT/ADCTB/PRQ/POLR08/001/00012 | imagem | fl.1v assento 2: João, n. 26/11/1899, mãe Ana de Jesus, Vale dos Pinheiros | próximo: óbito 1981 em Mosteiro
```

Sete campos, sempre na mesma ordem:

| Campo | O que é | Exemplo |
| --- | --- | --- |
| `data` | Dia da consulta | `2026-12-29` |
| `linha` | Ramo familiar | `oleiros`, `moncao`, `lisboa-paterno` |
| `pergunta` | O que se procurava | `batismos 1900` |
| `onde` | Código de referência, cota, ou sítio | `PT/ADCTB/PRQ/POLR08/001/00012` |
| `nível` | `imagem`, `registo`, `catálogo`, `informação`, `bloqueado`, `nada` | `imagem` |
| `resultado` | O que se viu, em factos | `fl.1v assento 2: João, n. 26/11/1899…` |
| `próximo` | A pergunta seguinte, já formulada | `óbito 1981 em Mosteiro` |

O campo `próximo` é o que transforma um registo num plano. Escreva-o sempre, mesmo que seja
«rever a imagem com mais contraste».

## Um modelo pronto a copiar

```markdown
| data | linha | pergunta | onde | nível | resultado | próximo |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-29 | moncao | batismos 1875 | geneapt /ato/aqa6v2wab0dsb | registo | Manuel Inácio, n.18/02, b.21/02, pais António Barreiro e Rita Inácia | ver imagem no Digitarq |
| 2026-12-29 | moncao | batismos 1875 | geneapt /ato/ae2xqs1waqw6a | registo | Manuel Augusto, n.20/03, b.27/03, pais Luciano Crespo e Maria do Carmo | comparar com o casamento do adulto |
| 2026-12-29 | moncao | casamento do Manuel adulto | — | nada | não pesquisado | perguntar à avó em que ano casou |
```

Repare na terceira linha: `nada` e «não pesquisado» também são resultado. Registam uma decisão
consciente.

## Que parte do livro viu?

As datas do catálogo não dizem que páginas leu. Junte à linha da consulta uma nota
de cobertura por sequência de atos.
Separe a posição no visualizador, o nome do ficheiro, o fólio e o número do assento.
Siga a ordem do visualizador. Ordenar pelos identificadores internos pode trocar as páginas.

No [livro PT/ADBJA/PRQ/MRA04/001/B048](https://digitarq.arquivos.pt/documentDetails/7091775149a649a48e7da0b3bbc8c7a1)
do Arquivo Distrital de Beja, a lista tem 56 imagens. Eis uma **amostra** lida em
30 de dezembro de 2026 (nível `imagem`).

| Sufixo do ficheiro | O que se lê |
| --- | --- |
| [m0003](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=35974760) | Batismo n.º 1, 6 de janeiro de 1900. |
| [m0050](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=35974788) | Batismo n.º 48, 30 de dezembro de 1900. |
| [m0052](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=35974790) | Impresso de batismo por preencher. |

Exemplo de linha de consulta com a posição na lista e o nome do ficheiro:

```
2026-12-30 | beja | batismos de 1900 | PT/ADBJA/PRQ/MRA04/001/B048 | imagem | posição 3, PT-ADBJA-PRQ-MRA04-001-B048_m0003.jpg, fólio não anotado, assento 1 | conferir o assento seguinte
```

Os extremos não garantem que se leram os 48 assentos. Se mudar o tipo de ato ou o ano,
abra nova linha. Se a numeração saltar, anote as imagens de ambos os lados, reveja os
versos e procure duplicados. Deixe o intervalo por verificar até explicar o salto.

## O diário como memória da conversa

Um assistente de conversa esquece. Se o trabalho durar mais de uma sessão, comece a nova conversa
assim:

> Vou continuar uma investigação. Colo-te o diário. Lê-o, diz-me em duas linhas onde parei, e
> propõe-me o próximo passo — um só. Não repitas nenhuma pesquisa que já esteja aqui.

E cole a tabela. Isto resolve o problema mais caro da investigação com assistentes: recomeçar do
zero.

No fim de cada sessão, peça:

> Resume a sessão em três partes: (1) o que ficou documentado, com a citação de cada facto;
> (2) o que ficou em hipótese; (3) as três próximas perguntas, por ordem de probabilidade de
> sucesso.

A terceira parte é a que faz avançar.

## Identificadores

Duas famílias de identificadores, curtas e estáveis:

- **Pessoas**: `P-0001`, `P-0002`. Nunca reutilize um número. Se descobrir que duas fichas são a
  mesma pessoa, una-as e escreva `P-0007 → P-0012 (fundidas em 2026-12-30, por óbito com filiação)`.
- **Fontes**: o `id` do ficheiro em [`../fontes/`](../fontes/), por exemplo `digitarq` ou
  `ad-castelo-branco`.

Com estes dois, uma linha do diário consegue apontar para tudo sem escrever nomes de arquivo por
extenso.

## O que guardar além das linhas

1. **Transcrições** em [`../exemplos/transcricao.md`](../exemplos/transcricao.md) como modelo.
2. **Citações completas** das fontes que sustentam cada facto documentado.
3. **Lista do que foi descartado**, com o motivo. É o capítulo que ninguém escreve e todos
   precisam.
4. **Fotografias dos documentos de família**, com a proveniência («gaveta da tia Amélia, 12/2026»).
5. **Perguntas em aberto para os vivos.** Uma lista separada, porque tem prazo: as pessoas que
   sabem estão a envelhecer.

## Onde guardar

Não complique. Três sítios, por ordem de robustez:

1. **Um ficheiro de texto** no computador, sincronizado ou não. Markdown ou CSV. Vive décadas.
2. **As notas do telemóvel**, para o registo imediato quando está à frente do ecrã do arquivo.
3. **Um repositório git**, se quiser histórico. Um `git log` do diário mostra a evolução das
   conclusões — incluindo as que foram corrigidas.

O que não serve: só a conversa. As conversas fecham, mudam de modelo, perdem anexos.

## Rotina de dez minutos

No fim de cada sessão, sem excepção:

1. Cole as linhas novas no ficheiro.
2. Escreva o resumo de três partes que pediu ao assistente.
3. Actualize a lista de descartados.
4. Deixe escrita a primeira frase da próxima sessão: «Amanhã procuro o óbito de 1981 em Mosteiro,
   para confirmar o nome da mãe.»

Essa frase é o que faz a diferença entre um passatempo e uma investigação.

## Próximo passo

Com o diário em ordem, o trabalho passa a acumular. [07 · Árvore e GEDCOM](07-arvore.md) trata de
o transformar num ficheiro que outras pessoas e programas conseguem abrir.
