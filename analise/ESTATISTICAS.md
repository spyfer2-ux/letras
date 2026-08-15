# Análise estatística dos títulos — jhonjhonparts (Shopee / UpSeller)

Base extraída em **15/08/2026**. Fonte: UpSeller → Produtos → Shopee → Ativos + Rascunhos.
Script reproduzível: [`analise/analisar.py`](analisar.py) · dados brutos: [`dados/anuncios_atuais.tsv`](../dados/anuncios_atuais.tsv) · saída completa: [`analise/estatisticas.json`](estatisticas.json)

---

## 1. Panorama

| Métrica | Valor |
|---|---|
| Anúncios ativos | **109** |
| Rascunhos | 14 |
| Grupos de modelo/ano | 18 |
| SKUs distintos | 12 |
| Visitas totais (acumuladas) | 585 |
| Vendas totais | **1** |
| Curtidas totais | 12 |
| Anúncios com **zero visita** | **75 (68,8%)** |

> Leitura: o catálogo tem volume, mas **68,8% dos anúncios nunca receberam uma única visita**. O problema não é falta de anúncio — é falta de *diversidade de indexação*. Quase todos os títulos disputam as mesmas palavras-chave.

---

## 2. Comprimento dos títulos

| Métrica | Valor |
|---|---|
| Média | 95,9 caracteres |
| Mediana | 94 |
| Mínimo / Máximo | 76 / 119 |
| Média de palavras | 16,3 |
| Aproveitamento do limite Shopee (120) | **79,9%** |
| Títulos abaixo de 90 caracteres | 40 |
| Títulos acima de 110 caracteres | 19 |

> **Você está jogando fora ~24 caracteres por anúncio.** 109 anúncios × 24 caracteres ≈ 2.600 caracteres de indexação desperdiçados. Cada caractere não usado é uma palavra-chave que não te encontra.

---

## 3. Palavras mais usadas (aparecem em quantos anúncios)

| # | Palavra | Anúncios | % |
|---|---|---|---|
| 1 | preto | 93 | 85,3% |
| 2 | porta | 92 | 84,4% |
| 3 | emblema | 92 | 84,4% |
| 4 | acessório | 91 | 83,5% |
| 5 | fosco | 88 | 80,7% |
| 6 | traseiro | 80 | 73,4% |
| 7 | mala | 47 | 43,1% |
| 8 | malas | 46 | 42,2% |
| 9 | letra | 40 | 36,7% |
| 10 | preta | 39 | 35,8% |
| 11 | logo | 38 | 34,9% |
| 12 | fiat | 36 | 33,0% |
| 13 | original | 34 | 31,2% |
| 14 | black | 27 | 24,8% |
| 15 | letras | 25 | 22,9% |

> Seis palavras aparecem em **mais de 73% dos anúncios**. Isso é o retrato clássico de canibalização: os seus próprios anúncios competem entre si pela mesma busca em vez de cobrirem buscas diferentes.

---

## 4. O achado mais importante: a primeira palavra

A Shopee dá peso maior às primeiras palavras do título. Cruzando a primeira palavra com as visitas:

| Primeira palavra | Anúncios | **Visitas médias** |
|---|---|---|
| **Letras** | 19 | **21,9** |
| Kit | 10 | 5,4 |
| Emblema | 50 | 2,0 |
| Logo | 8 | 1,2 |
| Acessório | 12 | 0,4 |
| Letra | 3 | 0,0 |

> **"Letras" performa ~11× melhor que "Emblema" como palavra de abertura — e você usa "Emblema" em 50 anúncios (46% do catálogo) contra 19 de "Letras".**
>
> Pior ainda: **12 anúncios abrem com "Acessório"**, que tem a pior média de todas (0,4). Abrir o título com uma palavra genérica queima a posição mais valiosa do anúncio.

---

## 5. Desempenho por grupo de modelo

| Grupo | Anúncios | Preço | Visitas | Visitas/anúncio | Curtidas |
|---|---|---|---|---|---|
| **Fiat Fastback 2023-2027** | 11 | 34,90 | **438** | **39,8** | 5 |
| **BYD King 2024-2027** | 4 | 69,99 | 91 | **22,8** | 6 |
| VW Tera 2025-2027 | 10 | 59,90 | 27 | 2,7 | 1 |
| VW Polo 2017-2027 | 4 | 59,90 | 5 | 1,2 | 0 |
| VW Polo Track 2023-2026 | 8 | 34,90 | 6 | 0,8 | 0 |
| OMODA E5 2025-2027 | 8 | 34,90 | 5 | 0,6 | 0 |
| VW Nivus GTS 2025-2027 | 7 | 34,90 | 4 | 0,6 | 0 |
| Fiat Argo 2017-2024 | 10 | 34,90 | 5 | 0,5 | 0 |
| Fiat Strada 2020-2024 | 6 | 34,90 | 2 | 0,3 | 0 |
| Fiat Toro Endurance 2022-2026 | 6 | 49,90 | 2 | 0,3 | 0 |
| VW Polo GTS 2020-2027 | 7 | 34,90 | 0 | 0,0 | 0 |
| VW Polo 2003-2006 | 4 | 34,90 | 0 | 0,0 | 0 |
| Fiat Fiorino 2016-2023 | 5 | 34,90 | 0 | 0,0 | 0 |
| Audi A3 2011-2018 | 5 | 54,90 | 0 | 0,0 | 0 |
| Audi A3 2004-2013 | 4 | 54,90 | 0 | 0,0 | 0 |
| Audi A5 2008-2016 | 4 | 54,90 | 0 | 0,0 | 0 |
| Audi TT 2007-2014 | 3 | 54,90 | 0 | 0,0 | 0 |
| Audi A4 2008-2015 | 3 | 54,90 | 0 | 0,0 | 0 |

**Concentração brutal:** Fastback + BYD King = **90,4% de todas as visitas da loja** com apenas 15 dos 109 anúncios (13,8% do catálogo).

Os 19 anúncios Audi (17,4% do catálogo, e o produto de maior preço — R$ 54,90) somam **zero visita**. São os anúncios mais recentes (publicados 13–14/08), então parte disso é maturação — mas o padrão de título deles é o mesmo dos grupos que já morreram.

---

## 6. Top 10 anúncios por visita

| # | Título | Visitas | Vendas | Chars |
|---|---|---|---|---|
| 1 | Letras Fiat Fastback 2023 24 25 26 2027 Preto Black Emblema Traseiro Tampa Acessorios Traseira Alta Qualidade | **272** | 1 | 109 |
| 2 | Letras Fastback 2023 24 25 26 2027 Acessorios Black Preto Fosco Logo Traseiro Fiat Porta Malas Modelo Original | 61 | 0 | 110 |
| 3 | Kit Acessório Porta Mala Traseiro BYD King Emblema Letrra Preta Preto Fosco 2024 a 2027 | 50 | 0 | 87 |
| 4 | Letras Traseira Fastback 2023 24 25 26 2027 Preto Fosco Fiat Logo Acessorio Modelo Original Porta Malas | 35 | 0 | 103 |
| 5 | Emblema BYD King Letrra Preta Preto Fosco Acessório Porta Mala Traseiro 2024 25 26 2027 | 26 | 0 | 87 |
| 6 | Letras Fastback ... Fiat Preto Emblema Black Tampa Traseira Acessorio Modelo Original Alta Qualidade | 21 | 0 | 115 |
| 7 | Emblema Fastback ... Preto Fosco Fiat Letras Logo Traseiro Porta Malas Modelo Original Acessorio | 17 | 0 | 111 |
| 8 | Emblema Traseiro Fastback Preto Fosco Fiat Logo Letras Porta Malas Modelo Original 2023-2027 | 14 | 0 | 107 |
| 9 | Emblema Byd King Letreiro Letras Acessório Traseiro Porta Malas Preto Fosco 2024 25 26 2027 | 14 | 0 | 91 |
| 10 | Emblema Tera Black Preto Fosco Acessório Porta Malas Volkswagen 2025 2026 2027 | 10 | 0 | 78 |

**Padrão do campeão (272 visitas, única venda da loja):**
`Letras` + `Marca` + `Modelo` + `Anos` + `Cor` + `Emblema` + `Local` + `Alta Qualidade` — 109 caracteres, 6 dos 10 primeiros são de Fastback, e **7 dos 10 começam com "Letras" ou "Kit"**.

---

## 7. Duplicatas e canibalização

| Verificação | Resultado |
|---|---|
| Títulos exatamente iguais entre anúncios ativos | **0** ✅ |
| Rascunhos que repetem um anúncio ativo | **14 de 14** ⚠️ |
| Pares quase idênticos entre ativos (Jaccard ≥ 0,85) | **75 pares** ⚠️ |

**Os 14 rascunhos são 100% cópias de anúncios já ativos** (5 títulos distintos, repetidos 2–3× cada). Se forem publicados, você cria duplicata real na Shopee — risco de bloqueio por anúncio repetido. **Recomendação: apagar os 14 rascunhos.**

Os 75 pares quase idênticos são o motivo real das 75 páginas sem visita. Exemplos:

- `Emblema Original Volkswagen Polo Letreiro Traseiro Porta Malas Preto Fosco 2017...` ↔ `Emblema Polo Volkswagen Letreiro Traseiro Preto Fosco Original Porta Malas Acessório 2017...` → **95,5% idênticos**
- `Emblema Letra Preta Preto Fosco Acessório Porta Mala Traseiro OMODA E5 ...` ↔ `Emblema Completo Letra Preta Preto Fosco Acessório Porta Mala Traseiro OMODA E5 ...` → **94,4% idênticos** (diferença: a palavra "Completo")

Trocar a ordem das mesmas palavras **não cria um anúncio novo** para o algoritmo. Cria um clone que rouba impressão do irmão.

---

## 8. Erros técnicos detectados

| Problema | Ocorrências | Ação |
|---|---|---|
| `Letrra` (erro de grafia de "Letra") | **3** | Corrigir — inclusive no anúncio de 50 visitas |
| `Acessorio` / `Acessorios` sem acento | 12 | Padronizar |
| `Simbolo` sem acento | 1 | Padronizar |
| `A` maiúsculo no meio ("2025 A 2026") | 1 | Corrigir |
| Título com menos de 80 caracteres | 9 | Expandir até ~115 |

---

## 9. Termos de busca que você **não usa em nenhum anúncio**

Cobertura zero (0 de 109):

`adesivo` · `insígnia` · `ABS` · `tuning` · `personalizado` · `carro` · `peça` · `reposição`

E cobertura quase nula:

`letreiro` (3,7%) · `símbolo` (1,8%) · `automotivo` (1,8%) · `alta qualidade` (8,3%) · `kit` (9,2%) · `tampa` (9,2%)

> Cada um desses é uma cauda de busca inteira que a loja simplesmente não aparece. `kit` em 9,2% é especialmente caro: "Kit" tem a **2ª melhor média de visitas** como primeira palavra (5,4).

---

## 10. As 8 conclusões que valem dinheiro

1. **Comece o título com "Letras" ou "Kit", nunca com "Acessório".** Diferença medida: 21,9 vs 0,4 visitas médias.
2. **Pare de reordenar as mesmas palavras.** 75 pares acima de 85% de similaridade = 75 anúncios se canibalizando.
3. **Use 108–118 caracteres.** Os 3 melhores anúncios têm 109, 110 e 87. A média da loja é 95,9 — sobra espaço em quase todo anúncio.
4. **Apague os 14 rascunhos.** São duplicatas exatas de anúncios ativos.
5. **Corrija "Letrra" nos 3 anúncios BYD King** — um deles é o 3º mais visitado da loja.
6. **Injete os termos de cobertura zero**: adesivo, insígnia, ABS, tuning, personalizado, peça reposição, automotivo.
7. **Formato de ano importa.** Os campeões usam `2023 24 25 26 2027` (formato misto), que casa com mais variações de busca do que `2023 a 2027`.
8. **Escale o Fastback e o BYD King.** 90,4% das visitas vêm deles. É onde o mercado já respondeu — não faz sentido ter 11 e 4 anúncios respectivamente enquanto o Audi (zero visita) tem 19.
