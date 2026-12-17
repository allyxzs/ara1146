# ARA 1146 · Guia de Saúde Bucal

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1146 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1146 logo" width="96" align="left">

**Palavras simples para uma boca saudável — um espelho de dentista que explica, nunca diagnostica.**

O ARA 1146 explica saúde bucal em linguagem simples: dez temas do dia a dia (escovação, fio dental, flúor, sensibilidade, gengiva que sangra, dor de dente, crianças, aparelho, boca seca, consultas), cada um com explicação calma, passos práticos, nível honesto de urgência e perguntas para fazer ao dentista — em inglês, português e espanhol. Local e privado, só biblioteca padrão do Python.

<br clear="left">

![Print da interface](assets/print.png)

## O que faz

- **10 temas em linguagem simples** — cada um escrito por completo em EN, PT e ES.
- **Passos, sem terrorismo** — o que fazer em casa, o que observar, quando marcar.
- **Urgência honesta (1–3)** — dor de dente é sinalizada como 'procure um dentista prontamente'; o guia nunca diagnostica.
- **Perguntas para fazer** — cinco boas perguntas para levar à consulta.
- **Página espelho de dentista** — toque em um tema, leia no espelho, receba o guia completo abaixo.
- **Trilíngue** — interface EN padrão com seletor PT/ES e preferência salva; CLI `--lang en|pt|es`.

![Gráfico gerado pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1146 demo
ARA 1146 Oral Health Guide — demo (2026-12-17)
Topic: Bleeding gums · Urgency: 2/3 · Steps: 4
Gums that bleed when you brush or floss are often irritated by plaque. Keep cleaning gentl...
Questions to ask your dentist: 5
```

Analise seus próprios dados de um arquivo JSON (veja `exemplo/tema.json`):

```console
./bin/ara1146 guide exemplo/tema.json
```

## Como rodar

```console
./bin/ara1146 serve     # http://127.0.0.1:11460
./bin/ara1146 demo
./bin/ara1146 guide exemplo/tema.json
./bin/ara1146 grafico assets/grafico.svg
make check
```

O inglês é o idioma padrão da interface; português e espanhol estão a um clique (seletor EN/PT/ES, preferência salva no navegador). A CLI aceita `--lang en|pt|es` onde imprime orientações.

## API

- `GET /` — interface web trilíngue (EN padrão, PT, ES)
- `GET /api/health` → `{"ok":true,"agente":"ara1146","porta":11460}`
- `GET /api/demo` — demo fictícia determinística em JSON
- `POST /api/guide` — {topic, lang, audience, concerns} → explicação, passos, urgência, perguntas

## Testes

Rode `make check`: executa toda a suíte (núcleo, health/demo HTTP, paridade do dicionário trilíngue — mesmas chaves em EN/PT/ES — e os três READMEs linkados), regenera o gráfico e compara byte a byte, e roda a demo e o arquivo de exemplo. Sem rede.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1`, sem conta, sem telemetria, sem CDN e sem chamada externa. Seus registros nunca saem desta máquina; nada é guardado a menos que você salve o JSON.

## Limites honestos

Isto é um companheiro de organização/educação, **não é aconselhamento médico nem diagnóstico**. Não examina você, não lê radiografias e não substitui um dentista. **Dor, inchaço, febre, trauma, dente quebrado ou sangramento que não para: procure um dentista prontamente** (urgência se o inchaço se espalhar ou houver dificuldade para respirar/engolir). Os limiares aqui são heurísticas simples de reflexão, não regras clínicas.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
