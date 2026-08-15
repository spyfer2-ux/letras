# letras — inteligência de títulos da loja jhonjhonparts

Análise completa da conta **UpSeller / Shopee** da loja `jhonjhonparts`, motor gerador de títulos únicos e mapa de oportunidades de novos anúncios.

**Base extraída em 15/08/2026** — 109 anúncios ativos + 14 rascunhos, canal Shopee (Mercado Livre ainda não conectado no UpSeller).

---

## Resultado em uma tela

| | |
|---|---|
| Anúncios ativos analisados | **109** |
| Anúncios com zero visita | **75 (68,8%)** |
| Vendas totais do catálogo | **1** |
| Pares de anúncios canibalizando entre si (≥85% iguais) | **75** |
| Rascunhos que são cópia exata de anúncio ativo | **14 de 14** |
| Títulos novos gerados aqui | **306** |
| Duplicatas nos títulos novos | **0** |

**O achado que mais vale:** títulos que começam com a palavra `Letras` têm **21,9 visitas médias**; os que começam com `Emblema`, **2,0**; com `Acessório`, **0,4**. E 46% do catálogo abre com `Emblema`.

---

## Mapa do repositório

```
letras/
├── dados/
│   └── anuncios_atuais.tsv        # base bruta: 123 títulos + SKU, preço, estoque, visitas, vendas, likes
├── analise/
│   ├── analisar.py                # script de análise (roda sozinho, sem dependências)
│   └── ESTATISTICAS.md            # ⭐ o relatório — 10 seções, comece por aqui
├── titulos/
│   ├── gerar_titulos.py           # motor combinatório com trava anti-duplicata
│   └── novos_titulos.csv          # ⭐ 306 títulos prontos p/ importar (grupo, SKU, preço, título, chars)
└── playbook/
    ├── PLAYBOOK_TITULOS.md        # ⭐ as 7 regras + fórmula + checklist de publicação
    └── OPORTUNIDADES.md           # modelos do Top 20 Fenabrave que você ainda não cobre
```

---

## A regra de ouro: nenhum título duplicado

O gerador ([`titulos/gerar_titulos.py`](titulos/gerar_titulos.py)) aplica quatro travas, nessa ordem:

1. **Igualdade normalizada** — o título é reduzido a minúsculas, sem acentos, sem pontuação, com espaços colapsados. Se bater com qualquer um dos 123 títulos existentes, é descartado.
2. **Igualdade entre gerados** — mesmo teste contra tudo que já foi aceito no lote.
3. **Anti-canibalização (Jaccard < 0,80)** — não basta ser diferente: o título precisa compartilhar menos de 80% das palavras com qualquer título existente ou irmão. É o que impede a loja de repetir o erro dos 75 pares quase idênticos.
4. **Limite Shopee** — entre 82 e 120 caracteres.

O script **aborta com erro** se qualquer duplicata escapar. Semente fixa (`20260815`), então rodar de novo produz exatamente o mesmo resultado.

```bash
python3 analise/analisar.py      # regenera estatisticas.json
python3 titulos/gerar_titulos.py # regenera novos_titulos.csv
```

**Verificação independente realizada em 15/08/2026:**

| Teste | Resultado |
|---|---|
| Títulos novos distintos entre si | 306 de 306 ✅ |
| Colisão com os 123 títulos existentes | 0 ✅ |
| Maior similaridade novo × existente | 0,750 |
| Maior similaridade novo × novo | 0,765 |
| Comprimento mín / máx | 82 / 120 |

---

## Por onde começar

1. Leia [`analise/ESTATISTICAS.md`](analise/ESTATISTICAS.md) — seção 4 (primeira palavra) e seção 7 (canibalização) são as que mudam faturamento.
2. ✅ **Feito (15/08/2026):** os 14 rascunhos duplicados foram excluídos no UpSeller (14 sucessos, 0 falhas).
3. ✅ **Feito (15/08/2026):** `Letrra`→`Letra` nos 3 BYD King, `Acessorio`→`Acessório` em 12 anúncios, `Simbolo`→`Símbolo` no Audi TT e `2025 A 2026`→`2025 a 2026` no OMODA — 17 anúncios atualizados e reenviados à Shopee. A base [`dados/anuncios_atuais.tsv`](dados/anuncios_atuais.tsv) já reflete os títulos corrigidos.
4. Importe [`titulos/novos_titulos.csv`](titulos/novos_titulos.csv) começando por Fastback e BYD King — juntos são 90,4% de todo o tráfego atual.
5. Use [`playbook/OPORTUNIDADES.md`](playbook/OPORTUNIDADES.md) para decidir o próximo molde: Onix, BYD Dolphin Mini, T-Cross, BYD Song e BYD Dolphin lideram a fila.

---

## Fontes

- Conta UpSeller: [Produtos → Shopee → Ativos](https://app.upseller.com/pt/products/shopee/active) e [Rascunhos](https://app.upseller.com/pt/products/shopee/drafts)
- [CNN Brasil — 20 carros mais vendidos em julho de 2026](https://www.cnnbrasil.com.br/auto/confira-quais-foram-os-20-carros-mais-vendidos-em-julho-de-2026/)
- [Fenabrave](https://www.fenabrave.online/)
# letras — inteligência de títulos da loja jhonjhonparts

Análise completa da conta **UpSeller / Shopee** da loja `jhonjhonparts`, motor gerador de títulos únicos e mapa de oportunidades de novos anúncios.

**Base extraída em 15/08/2026** — 109 anúncios ativos + 14 rascunhos, canal Shopee (Mercado Livre ainda não conectado no UpSeller).

---

## Resultado em uma tela

| | |
|---|---|
| Anúncios ativos analisados | **109** |
| Anúncios com zero visita | **75 (68,8%)** |
| Vendas totais do catálogo | **1** |
| Pares de anúncios canibalizando entre si (≥85% iguais) | **75** |
| Rascunhos que são cópia exata de anúncio ativo | **14 de 14** |
| Títulos novos gerados aqui | **306** |
| Duplicatas nos títulos novos | **0** |

**O achado que mais vale:** títulos que começam com a palavra `Letras` têm **21,9 visitas médias**; os que começam com `Emblema`, **2,0**; com `Acessório`, **0,4**. E 46% do catálogo abre com `Emblema`.

---

## Mapa do repositório

```
letras/
├── dados/
│   └── anuncios_atuais.tsv        # base bruta: 123 títulos + SKU, preço, estoque, visitas, vendas, likes
├── analise/
│   ├── analisar.py                # script de análise (roda sozinho, sem dependências)
│   └── ESTATISTICAS.md            # ⭐ o relatório — 10 seções, comece por aqui
├── titulos/
│   ├── gerar_titulos.py           # motor combinatório com trava anti-duplicata
│   └── novos_titulos.csv          # ⭐ 306 títulos prontos p/ importar (grupo, SKU, preço, título, chars)
└── playbook/
    ├── PLAYBOOK_TITULOS.md        # ⭐ as 7 regras + fórmula + checklist de publicação
    └── OPORTUNIDADES.md           # modelos do Top 20 Fenabrave que você ainda não cobre
```

---

## A regra de ouro: nenhum título duplicado

O gerador ([`titulos/gerar_titulos.py`](titulos/gerar_titulos.py)) aplica quatro travas, nessa ordem:

1. **Igualdade normalizada** — o título é reduzido a minúsculas, sem acentos, sem pontuação, com espaços colapsados. Se bater com qualquer um dos 123 títulos existentes, é descartado.
2. **Igualdade entre gerados** — mesmo teste contra tudo que já foi aceito no lote.
3. **Anti-canibalização (Jaccard < 0,80)** — não basta ser diferente: o título precisa compartilhar menos de 80% das palavras com qualquer título existente ou irmão. É o que impede a loja de repetir o erro dos 75 pares quase idênticos.
4. **Limite Shopee** — entre 82 e 120 caracteres.

O script **aborta com erro** se qualquer duplicata escapar. Semente fixa (`20260815`), então rodar de novo produz exatamente o mesmo resultado.

```bash
python3 analise/analisar.py      # regenera estatisticas.json
python3 titulos/gerar_titulos.py # regenera novos_titulos.csv
```

**Verificação independente realizada em 15/08/2026:**

| Teste | Resultado |
|---|---|
| Títulos novos distintos entre si | 306 de 306 ✅ |
| Colisão com os 123 títulos existentes | 0 ✅ |
| Maior similaridade novo × existente | 0,750 |
| Maior similaridade novo × novo | 0,765 |
| Comprimento mín / máx | 82 / 120 |

---

## Por onde começar

1. Leia [`analise/ESTATISTICAS.md`](analise/ESTATISTICAS.md) — seção 4 (primeira palavra) e seção 7 (canibalização) são as que mudam faturamento.
2. **Apague os 14 rascunhos** no UpSeller. São duplicatas exatas de anúncios ativos e podem gerar bloqueio por anúncio repetido.
3. **Corrija `Letrra` → `Letra`** nos 3 anúncios BYD King (um deles é o 3º mais visitado da loja).
4. Importe [`titulos/novos_titulos.csv`](titulos/novos_titulos.csv) começando por Fastback e BYD King — juntos são 90,4% de todo o tráfego atual.
5. Use [`playbook/OPORTUNIDADES.md`](playbook/OPORTUNIDADES.md) para decidir o próximo molde: Onix, BYD Dolphin Mini, T-Cross, BYD Song e BYD Dolphin lideram a fila.

---

## Fontes

- Conta UpSeller: [Produtos → Shopee → Ativos](https://app.upseller.com/pt/products/shopee/active) e [Rascunhos](https://app.upseller.com/pt/products/shopee/drafts)
- [CNN Brasil — 20 carros mais vendidos em julho de 2026](https://www.cnnbrasil.com.br/auto/confira-quais-foram-os-20-carros-mais-vendidos-em-julho-de-2026/)
- [Fenabrave](https://www.fenabrave.online/)
