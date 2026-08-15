# Playbook de títulos — jhonjhonparts (Shopee)

Regras derivadas dos dados reais da conta, não de teoria genérica. Cada regra abaixo sai de [`analise/ESTATISTICAS.md`](../analise/ESTATISTICAS.md).

---

## A fórmula

```
[GANCHO] [MODELO] [ANOS] [COR] [TIPO SECUNDÁRIO] [LOCAL] [QUALIDADE]
```

Alvo: **108 a 118 caracteres**. Nunca abaixo de 95. Limite Shopee: 120.

**Exemplo real (272 visitas, única venda da loja):**
```
Letras Fiat Fastback 2023 24 25 26 2027 Preto Black Emblema Traseiro Tampa Acessorios Traseira Alta Qualidade
└GANCHO┘└MARCA┘└MODELO┘└─── ANOS ────┘└── COR ──┘└─ TIPO 2º ─┘└──── LOCAL ────┘└──── QUALIDADE ────┘  109 chars
```

---

## Regra 1 — O gancho (primeira palavra)

Medido na sua conta:

| Gancho | Visitas médias | Usar? |
|---|---|---|
| **Letras** | 21,9 | ✅ preferencial |
| **Kit** | 5,4 | ✅ alternar |
| Emblema | 2,0 | ⚠️ só para variar |
| Logo | 1,2 | ⚠️ pouco |
| Acessório | 0,4 | ❌ **nunca abrir com isso** |
| Letra (singular) | 0,0 | ❌ |

**Distribuição recomendada num lote de 17 títulos por modelo:**
6× `Letras` · 4× `Kit` · 4× `Emblema` · 2× `Logo/Símbolo/Insígnia` · 1× `Aplique/Letreiro`

---

## Regra 2 — Formato dos anos (rotacionar os 4)

Cada formato casa com um jeito diferente de o cliente digitar. Use os quatro alternadamente dentro do mesmo modelo:

| Formato | Exemplo |
|---|---|
| Completo | `2023 2024 2025 2026 2027` |
| Misto ⭐ | `2023 24 25 26 2027` ← formato dos 5 melhores anúncios |
| Intervalo | `2023 a 2027` |
| Curto | `23 24 25 26 27` |

---

## Regra 3 — Nunca reordenar as mesmas palavras

Sua loja tem **75 pares acima de 85% de similaridade**. Trocar `Emblema Letra Preta ... OMODA E5` por `Emblema Completo Letra Preta ... OMODA E5` não cria anúncio novo — cria clone que rouba impressão do irmão.

**Critério objetivo:** dois títulos do mesmo modelo devem compartilhar **menos de 80% das palavras** (índice de Jaccard). O gerador deste repositório aplica esse filtro automaticamente.

Na prática, para ser um título de verdade novo, mude pelo menos **três** destes ao mesmo tempo:
gancho · formato do ano · variante de cor · variante de local · termo de qualidade

---

## Regra 4 — Vocabulário rotativo

Não repita o mesmo bloco em todos os anúncios. Rode dentro de cada família:

| Slot | Variações |
|---|---|
| **Tipo (letras)** | Emblema · Letras · Letra · Logo · Letreiro · Nome · Kit Emblema · Kit Letras · Emblema Completo · Aplique · Insígnia · Símbolo · Emblema Traseiro · Letras Traseiras · Kit Logo |
| **Tipo (Audi)** | Argolas · Anéis · Emblema Argolas · Símbolo Argolas · Logo Argolas · Kit Argolas · Insígnia Argolas · Emblema Anéis · Aplique Argolas · Kit Anéis |
| **Cor** | Preto Fosco · Preta Preto Fosco · Preto Black · Pretas Black · Black Preto Fosco · Preta Fosco · Preto Fosco Black · Pretas Fosco |
| **Local** | Porta Malas · Porta Mala Traseiro · Tampa Traseira · Traseiro Porta Malas · Tampa Porta Malas · Traseira Porta Mala · Porta Mala Tampa Traseira · Traseiro Tampa · Mala Traseira |
| **Qualidade** | Modelo Original · Alta Qualidade · Original · Alta Qualidade Original · Peça Reposição · ABS Alta Qualidade · Modelo Original Alta Qualidade |
| **Acessório** | Acessório · Acessórios · Acessório Automotivo · Acessório Carro · Acessório Tuning · Acessório Personalizado |

---

## Regra 5 — Injetar os termos de cobertura zero

Estes **não aparecem em nenhum** dos seus 109 anúncios. Cada um é uma cauda de busca inteira que sua loja não alcança:

`adesivo` · `insígnia` · `ABS` · `tuning` · `personalizado` · `carro` · `peça` · `reposição`

E estes estão quase zerados — vale reforçar: `letreiro` (3,7%) · `símbolo` (1,8%) · `automotivo` (1,8%) · `kit` (9,2%) · `tampa` (9,2%) · `alta qualidade` (8,3%).

---

## Regra 6 — Higiene

- ❌ `Letrra` → ✅ `Letra` (3 anúncios BYD King, um deles é o 3º mais visitado)
- ❌ `Acessorio` → ✅ `Acessório` (12 anúncios)
- ❌ `Simbolo` → ✅ `Símbolo`
- ❌ `2025 A 2026` → ✅ `2025 a 2026`
- ❌ Título com menos de 80 caracteres (9 anúncios) → expandir até ~115

---

## Regra 7 — Onde investir o volume

90,4% das visitas vêm de **Fastback + BYD King** (15 anúncios). Os 19 anúncios Audi somam zero.

**Ordem de publicação recomendada dos 306 títulos gerados:**

1. Fastback (17) — já valida, escalar primeiro
2. BYD King (17) — 2ª melhor conversão de visita
3. Tera (17) — 3º maior tráfego + ticket de R$ 59,90
4. Strada, Argo, Toro Endurance (51) — carros nº 1, 5 e 12 do Brasil
5. Polo, Polo Track, Polo GTS (51) — carro nº 2 do Brasil
6. Nivus GTS, OMODA E5, Fiorino (51) — completar catálogo
7. Audi TT/A3/A4/A5 (85) — corrigir padrão de título antes de escalar

---

## Checklist antes de publicar qualquer título

- [ ] Entre 95 e 120 caracteres
- [ ] Começa com `Letras` ou `Kit` (ou variando conscientemente)
- [ ] Modelo + ano presentes
- [ ] Não é igual a nenhum título já publicado (rodar o gerador, não conferir no olho)
- [ ] Compartilha < 80% das palavras com qualquer irmão do mesmo modelo
- [ ] Sem `Letrra`, sem `Acessorio` sem acento, sem `A` maiúsculo no meio
- [ ] Contém pelo menos 1 termo de cobertura zero
