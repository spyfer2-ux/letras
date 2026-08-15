#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador combinatorio de titulos Shopee para jhonjhonparts.

REGRA DE OURO: nenhum titulo gerado pode ser igual (normalizado) a um titulo que
ja existe na conta (ativos + rascunhos), nem igual a outro titulo gerado.
Alem disso, aplica-se um filtro anti-canibalizacao: titulos com Jaccard >= 0.80
contra qualquer titulo existente ou ja aceito sao descartados.
"""
import csv, re, random, unicodedata, json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 20260815
LIMITE = 120          # limite de caracteres da Shopee
MIN_LEN = 82          # nao aceitar titulo curto: desperdicio de indexacao
ALVO_POR_GRUPO = 17
JACCARD_MAX = 0.80

random.seed(SEED)

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

def jac(a, b):
    A, B = set(a.split()), set(b.split())
    return len(A & B) / len(A | B)

# ------------------------------------------------------------------ pools comuns
COR = ["Preto Fosco", "Preta Preto Fosco", "Preto Black", "Pretas Black",
       "Black Preto Fosco", "Preta Fosco", "Preto Fosco Black", "Pretas Fosco"]
LOCAL = ["Porta Malas", "Porta Mala Traseiro", "Tampa Traseira", "Traseiro Porta Malas",
         "Tampa Porta Malas", "Traseira Porta Mala", "Porta Mala Tampa Traseira",
         "Traseiro Tampa", "Mala Traseira"]
QUAL = ["Modelo Original", "Alta Qualidade", "Original", "Alta Qualidade Original",
        "Peça Reposição", "ABS Alta Qualidade", "Modelo Original Alta Qualidade"]
ACES = ["Acessório", "Acessórios", "Acessório Automotivo", "Acessório Carro",
        "Acessório Tuning", "Acessório Personalizado"]

TIPO_LETRA = ["Emblema", "Letras", "Letra", "Logo", "Letreiro", "Nome", "Kit Emblema",
              "Kit Letras", "Emblema Completo", "Aplique", "Insígnia", "Símbolo",
              "Emblema Traseiro", "Letras Traseiras", "Kit Logo"]
TIPO_ARGOLA = ["Argolas", "Anéis", "Emblema Argolas", "Símbolo Argolas", "Logo Argolas",
               "Kit Argolas", "Insígnia Argolas", "Emblema", "Logo", "Emblema Anéis",
               "Aplique Argolas", "Kit Emblema Argolas", "Símbolo", "Argolas Emblema",
               "Kit Anéis"]

TEMPLATES = [
    ["TIPO", "MARCA", "MODELO", "COR", "LOCAL", "QUAL", "ANOS"],
    ["TIPO", "MODELO", "COR", "ACES", "LOCAL", "ANOS"],
    ["MODELO", "TIPO", "COR", "LOCAL", "ACES", "ANOS"],
    ["ACES", "LOCAL", "MODELO", "TIPO", "COR", "ANOS"],
    ["TIPO", "LOCAL", "MODELO", "MARCA", "COR", "ANOS"],
    ["TIPO", "COR", "MODELO", "MARCA", "LOCAL", "QUAL", "ANOS"],
    ["ACES", "TIPO", "MODELO", "COR", "LOCAL", "QUAL", "ANOS"],
    ["TIPO", "MODELO", "ANOS", "COR", "LOCAL", "QUAL"],
    ["MODELO", "ANOS", "TIPO", "COR", "LOCAL", "ACES"],
    ["TIPO", "MARCA", "MODELO", "ANOS", "COR", "LOCAL"],
    ["TIPO", "MODELO", "LOCAL", "COR", "QUAL", "ACES", "ANOS"],
    ["MARCA", "MODELO", "TIPO", "LOCAL", "COR", "ANOS"],
]

# ------------------------------------------------------------------ grupos
def anos(*variantes): return list(variantes)

GRUPOS = [
  dict(g="Audi TT 2007-2014", marca="Audi", modelo="Audi TT", sku="001AUDI", preco="54,90",
       tipo=TIPO_ARGOLA, anos=anos("2007 2008 2009 2010 2011 2012 2013 2014", "2007 a 2014",
                                   "2007 08 09 10 11 12 2013 2014", "07 08 09 10 11 12 13 14")),
  dict(g="Audi A3 2004-2013", marca="Audi", modelo="Audi A3", sku="001AUDI", preco="54,90",
       tipo=TIPO_ARGOLA, anos=anos("2004 2005 2006 2007 2008 2009 2010 2011 2012 2013", "2004 a 2013",
                                   "2004 05 06 07 08 09 10 11 12 2013", "04 05 06 07 08 09 10 11 12 13")),
  dict(g="Audi A3 2011-2018", marca="Audi", modelo="Audi A3", sku="001AUDI", preco="54,90",
       tipo=TIPO_ARGOLA, anos=anos("2011 2012 2013 2014 2015 2016 2017 2018", "2011 a 2018",
                                   "2011 12 13 14 15 16 17 2018", "11 12 13 14 15 16 17 18")),
  dict(g="Audi A4 2008-2015", marca="Audi", modelo="Audi A4", sku="001AUDI", preco="54,90",
       tipo=TIPO_ARGOLA, anos=anos("2008 2009 2010 2011 2012 2013 2014 2015", "2008 a 2015",
                                   "2008 09 10 11 12 13 14 2015", "08 09 10 11 12 13 14 15")),
  dict(g="Audi A5 2008-2016", marca="Audi", modelo="Audi A5", sku="001AUDI", preco="54,90",
       tipo=TIPO_ARGOLA, anos=anos("2008 2009 2010 2011 2012 2013 2014 2015 2016", "2008 a 2016",
                                   "2008 09 10 11 12 13 14 15 2016", "08 09 10 11 12 13 14 15 16")),
  dict(g="VW Polo 2003-2006", marca="Volkswagen", modelo="Polo", sku="001POLO", preco="34,90",
       tipo=TIPO_LETRA, extra=["zoinho", "zoião", "zoinho zoião"],
       anos=anos("2003 2004 2005 2006", "2003 a 2006", "2003 04 05 2006", "03 04 05 06")),
  dict(g="VW Polo 2017-2027", marca="Volkswagen", modelo="Polo", sku="001POLO", preco="59,90",
       tipo=TIPO_LETRA, anos=anos("2017 a 2027", "2017 18 19 20 21 22 23 24 25 26 2027",
                                  "17 18 19 20 21 22 23 24 25 26 27", "2017 2018 2019 2020 2021 a 2027")),
  dict(g="VW Polo Track 2023-2026", marca="Volkswagen", modelo="Polo Track", sku="002POLOTRACK", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2023 2024 2025 2026", "2023 a 2026", "2023 24 25 2026", "23 24 25 26")),
  dict(g="VW Polo GTS 2020-2027", marca="Volkswagen", modelo="Polo GTS", sku="-", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2020 2021 2022 2023 2024 2025 2026", "2020 a 2027",
                                  "2020 21 22 23 24 25 26 2027", "20 21 22 23 24 25 26 27")),
  dict(g="Fiat Fiorino 2016-2023", marca="Fiat", modelo="Fiorino", sku="001FIORINO", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2016 2017 2018 2019 2020 2021 2022 2023", "2016 a 2023",
                                  "2016 17 18 19 20 21 22 2023", "16 17 18 19 20 21 22 23")),
  dict(g="Fiat Argo 2017-2024", marca="Fiat", modelo="Argo", sku="002ARGO", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2017 2018 2019 2020 2021 2022 2023 2024", "2017 a 2024",
                                  "2017 18 19 20 21 22 23 2024", "17 18 19 20 21 22 23 24")),
  dict(g="Fiat Fastback 2023-2027", marca="Fiat", modelo="Fastback", sku="FSB-ABS-PRT", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2023 2024 2025 2026 2027", "2023 a 2027",
                                  "2023 24 25 26 2027", "23 24 25 26 27")),
  dict(g="Fiat Strada 2020-2024", marca="Fiat", modelo="Strada", sku="003STRADA", preco="34,90",
       tipo=TIPO_LETRA, extra=["Freedom", "Endurance", "Volcano", "Ranch"],
       anos=anos("2020 2021 2022 2023 2024", "2020 a 2024", "2020 21 22 23 2024", "20 21 22 23 24")),
  dict(g="Fiat Toro Endurance 2022-2026", marca="Fiat", modelo="Toro Endurance", sku="002ENDURANCE", preco="49,90",
       tipo=TIPO_LETRA, anos=anos("2022 2023 2024 2025 2026", "2022 a 2026",
                                  "2022 23 24 25 2026", "22 23 24 25 26")),
  dict(g="VW Tera 2025-2027", marca="Volkswagen", modelo="Tera", sku="002TERA", preco="59,90",
       tipo=TIPO_LETRA, anos=anos("2025 2026 2027", "2025 a 2027", "25 26 27", "2025 26 2027")),
  dict(g="VW Nivus GTS 2025-2027", marca="Volkswagen", modelo="Nivus GTS", sku="002NIVUS", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2025 2026 2027", "2025 a 2027", "25 26 27", "2025 26 2027")),
  dict(g="OMODA E5 2025-2027", marca="Omoda", modelo="OMODA E5", sku="002OMODA", preco="34,90",
       tipo=TIPO_LETRA, anos=anos("2025 2026 2027", "2025 a 2027", "25 26 27", "2025 26 2027")),
  dict(g="BYD King 2024-2027", marca="BYD", modelo="BYD King", sku="001BYDCombo", preco="69,99",
       tipo=TIPO_LETRA, anos=anos("2024 2025 2026 2027", "2024 a 2027",
                                  "2024 25 26 2027", "24 25 26 27")),
]

# ------------------------------------------------------------------ base existente
rows = list(csv.DictReader((BASE / "dados" / "anuncios_atuais.tsv").open(encoding="utf-8"), delimiter="\t"))
existentes_norm = {norm(r["titulo"]) for r in rows}
existentes_list = list(existentes_norm)

def montar(gr, tpl, escolhas):
    partes = []
    for slot in tpl:
        if slot == "MARCA":
            # nao repetir a marca quando ela ja faz parte do nome do modelo
            if norm(gr["marca"]) not in norm(gr["modelo"]):
                partes.append(gr["marca"])
        elif slot == "MODELO": partes.append(gr["modelo"])
        elif slot == "ANOS":   partes.append(escolhas["ANOS"])
        else:                  partes.append(escolhas[slot])
    t = " ".join(partes)
    t = re.sub(r"\b(\w+)( \1\b)+", r"\1", t)
    return re.sub(r"\s+", " ", t).strip()

resultado = []
relatorio = []

for gr in GRUPOS:
    tipos = gr["tipo"]
    candidatos = []
    for tpl in TEMPLATES:
        for _ in range(400):
            esc = {"TIPO": random.choice(tipos), "COR": random.choice(COR),
                   "LOCAL": random.choice(LOCAL), "QUAL": random.choice(QUAL),
                   "ACES": random.choice(ACES), "ANOS": random.choice(gr["anos"])}
            t = montar(gr, tpl, esc)
            if gr.get("extra") and random.random() < 0.35 and len(t) < 100:
                t = t + " " + random.choice(gr["extra"])
            if MIN_LEN <= len(t) <= LIMITE:
                candidatos.append(t)
    random.shuffle(candidatos)

    aceitos, aceitos_norm = [], []
    for t in candidatos:
        n = norm(t)
        if n in existentes_norm: continue
        if any(jac(n, e) >= JACCARD_MAX for e in existentes_list): continue
        if any(jac(n, a) >= JACCARD_MAX for a in aceitos_norm): continue
        aceitos.append(t); aceitos_norm.append(n); existentes_norm.add(n); existentes_list.append(n)
        if len(aceitos) >= ALVO_POR_GRUPO: break

    for t in aceitos:
        resultado.append({"grupo": gr["g"], "sku_sugerido": gr["sku"], "preco_referencia": gr["preco"],
                          "titulo": t, "caracteres": len(t)})
    relatorio.append({"grupo": gr["g"], "gerados": len(aceitos), "candidatos_avaliados": len(candidatos)})

# ------------------------------------------------------------------ verificacao final
ns = [norm(r["titulo"]) for r in resultado]
assert len(ns) == len(set(ns)), "DUPLICATA entre titulos gerados!"
base = {norm(r["titulo"]) for r in rows}
assert not (set(ns) & base), "DUPLICATA contra titulo existente!"
assert all(r["caracteres"] <= LIMITE for r in resultado), "titulo acima de 120 caracteres"

with (BASE / "titulos" / "novos_titulos.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["grupo", "sku_sugerido", "preco_referencia", "titulo", "caracteres"])
    w.writeheader(); w.writerows(resultado)

(BASE / "titulos" / "relatorio_geracao.json").write_text(
    json.dumps({"total": len(resultado), "seed": SEED, "limite_char": LIMITE,
                "min_char": MIN_LEN, "jaccard_max": JACCARD_MAX,
                "por_grupo": relatorio}, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"OK  {len(resultado)} titulos novos, 0 duplicatas")
for r in relatorio: print(f"  {r['grupo']:<32} {r['gerados']:>3}")
