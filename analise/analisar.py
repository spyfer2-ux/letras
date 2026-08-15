#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Analise estatistica dos titulos de anuncios da conta UpSeller (loja jhonjhonparts / Shopee)."""
import csv, re, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TSV = BASE / "dados" / "anuncios_atuais.tsv"

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

rows = list(csv.DictReader(TSV.open(encoding="utf-8"), delimiter="\t"))
ativos = [r for r in rows if r["status"] == "ativo"]
rascunhos = [r for r in rows if r["status"] == "rascunho"]

STOP = {"de", "da", "do", "a", "e", "para", "com", "em"}

# ---------- grupos de modelo ----------
def grupo(r):
    t = norm(r["titulo"])
    if "audi tt" in t: return "Audi TT 2007-2014"
    if "audi a3" in t:
        return "Audi A3 2011-2018" if "2011" in t else "Audi A3 2004-2013"
    if "audi a4" in t: return "Audi A4 2008-2015"
    if "audi a5" in t: return "Audi A5 2008-2016"
    if "polo track" in t: return "VW Polo Track 2023-2026"
    if "polo gts" in t: return "VW Polo GTS 2020-2027"
    if "polo" in t:
        return "VW Polo 2003-2006" if "2003" in t else "VW Polo 2017-2027"
    if "fiorino" in t: return "Fiat Fiorino 2016-2023"
    if "argo" in t: return "Fiat Argo 2017-2024"
    if "fastback" in t: return "Fiat Fastback 2023-2027"
    if "strada" in t: return "Fiat Strada 2020-2024"
    if "toro" in t or "endurance" in t: return "Fiat Toro Endurance 2022-2026"
    if "tera" in t: return "VW Tera 2025-2027"
    if "nivus" in t: return "VW Nivus GTS 2025-2027"
    if "omoda" in t: return "OMODA E5 2025-2027"
    if "byd" in t: return "BYD King 2024-2027"
    return "OUTROS"

for r in rows:
    r["grupo"] = grupo(r)
    r["visitas_i"] = int(r["visitas"]); r["vendas_i"] = int(r["vendas"]); r["likes_i"] = int(r["likes"])
    r["len"] = len(r["titulo"]); r["nwords"] = len(r["titulo"].split())

out = {}

# ---------- 1. panorama ----------
out["panorama"] = {
    "anuncios_ativos": len(ativos),
    "rascunhos": len(rascunhos),
    "grupos_de_modelo": len({r["grupo"] for r in ativos}),
    "skus_distintos": len({r["sku"] for r in ativos if r["sku"] != "-"}),
    "visitas_totais": sum(r["visitas_i"] for r in ativos),
    "vendas_totais": sum(r["vendas_i"] for r in ativos),
    "likes_totais": sum(r["likes_i"] for r in ativos),
    "anuncios_com_zero_visita": sum(1 for r in ativos if r["visitas_i"] == 0),
}

# ---------- 2. comprimento ----------
lens = sorted(r["len"] for r in ativos)
out["comprimento"] = {
    "media_caracteres": round(sum(lens) / len(lens), 1),
    "mediana": lens[len(lens) // 2],
    "min": lens[0], "max": lens[-1],
    "media_palavras": round(sum(r["nwords"] for r in ativos) / len(ativos), 1),
    "limite_shopee": 120,
    "media_de_aproveitamento_do_limite_pct": round(sum(lens) / len(lens) / 120 * 100, 1),
    "abaixo_de_90_caracteres": sum(1 for l in lens if l < 90),
    "acima_de_110_caracteres": sum(1 for l in lens if l > 110),
}

# ---------- 3. palavras ----------
words = Counter()
for r in ativos:
    for w in set(norm(r["titulo"]).split()):
        if w in STOP or w.isdigit(): continue
        words[w] += 1
out["top_palavras"] = [{"palavra": w, "anuncios": c, "pct": round(c / len(ativos) * 100, 1)}
                       for w, c in words.most_common(30)]

# ---------- 4. primeira palavra ----------
first = Counter(r["titulo"].split()[0] for r in ativos)
firstperf = defaultdict(list)
for r in ativos:
    firstperf[r["titulo"].split()[0]].append(r["visitas_i"])
out["primeira_palavra"] = [
    {"palavra": w, "anuncios": c, "visitas_medias": round(sum(firstperf[w]) / len(firstperf[w]), 1)}
    for w, c in first.most_common()
]

# ---------- 5. por grupo ----------
g = defaultdict(list)
for r in ativos: g[r["grupo"]].append(r)
out["por_grupo"] = sorted([
    {"grupo": k,
     "anuncios": len(v),
     "preco": v[0]["preco"],
     "visitas": sum(x["visitas_i"] for x in v),
     "vendas": sum(x["vendas_i"] for x in v),
     "likes": sum(x["likes_i"] for x in v),
     "visitas_por_anuncio": round(sum(x["visitas_i"] for x in v) / len(v), 1),
     "len_medio": round(sum(x["len"] for x in v) / len(v), 1)}
    for k, v in g.items()], key=lambda x: -x["visitas"])

# ---------- 6. top desempenho ----------
out["top_10_visitas"] = [{"titulo": r["titulo"], "visitas": r["visitas_i"], "vendas": r["vendas_i"],
                          "likes": r["likes_i"], "len": r["len"]}
                         for r in sorted(ativos, key=lambda r: -r["visitas_i"])[:10]]

# ---------- 7. duplicatas e canibalizacao ----------
n_ativos = Counter(norm(r["titulo"]) for r in ativos)
out["duplicatas_exatas_entre_ativos"] = [t for t, c in n_ativos.items() if c > 1]
set_ativos = set(n_ativos)
dup_rasc = [r["titulo"] for r in rascunhos if norm(r["titulo"]) in set_ativos]
out["rascunhos_que_repetem_anuncio_ativo"] = {
    "quantidade": len(dup_rasc),
    "titulos_distintos": sorted(set(dup_rasc)),
}

def jac(a, b):
    A, B = set(a.split()), set(b.split())
    return len(A & B) / len(A | B)
pares = []
na = [(r["titulo"], norm(r["titulo"]), r["grupo"]) for r in ativos]
for i in range(len(na)):
    for j in range(i + 1, len(na)):
        if na[i][2] != na[j][2]: continue
        s = jac(na[i][1], na[j][1])
        if s >= 0.85: pares.append({"a": na[i][0], "b": na[j][0], "similaridade": round(s, 3)})
out["pares_quase_identicos_jaccard_085"] = {"quantidade": len(pares),
                                            "exemplos": sorted(pares, key=lambda p: -p["similaridade"])[:12]}

# ---------- 8. erros de grafia ----------
problemas = defaultdict(list)
for r in ativos:
    t = r["titulo"]
    if "Letrra" in t: problemas["erro_ortografico_Letrra"].append(t)
    if re.search(r"\bAcessorio", t) or re.search(r"\bAcessorios", t): problemas["sem_acento_Acessorio"].append(t)
    if "Simbolo" in t: problemas["sem_acento_Simbolo"].append(t)
    if " A 2026" in t: problemas["A_maiusculo_no_meio"].append(t)
    if r["len"] < 80: problemas["titulo_curto_menos_80_char"].append(t)
    if not re.search(r"\b(19|20)\d{2}\b", t): problemas["sem_ano_no_titulo"].append(t)
out["problemas_detectados"] = {k: {"quantidade": len(v), "exemplos": v[:5]} for k, v in problemas.items()}

# ---------- 9. cobertura de termos de busca ----------
termos = ["emblema", "letras", "letra", "logo", "simbolo", "adesivo", "insignia", "letreiro",
          "kit", "traseiro", "traseira", "porta malas", "porta mala", "tampa", "preto", "preta",
          "pretas", "black", "fosco", "original", "alta qualidade", "acessorio", "abs",
          "tuning", "personalizado", "carro", "automotivo", "peca", "reposicao", "nome"]
cov = []
for t in termos:
    c = sum(1 for r in ativos if t in norm(r["titulo"]))
    cov.append({"termo": t, "anuncios": c, "pct": round(c / len(ativos) * 100, 1)})
out["cobertura_de_termos"] = sorted(cov, key=lambda x: -x["anuncios"])

(BASE / "analise" / "estatisticas.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: (v if not isinstance(v, list) else f"[{len(v)} itens]") for k, v in out.items()},
                 ensure_ascii=False, indent=2)[:3000])
