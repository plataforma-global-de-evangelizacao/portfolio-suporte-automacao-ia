#!/usr/bin/env python3
"""Classificador local de chamados, com sugestões revisáveis."""
import argparse
import json
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).with_name("exemplos.json")
STOP = set("a o os as de da do das dos e em na no nas nos com sem por para um uma que meu minha eu esta estou isso esse essa ao".split())
LIMIAR = 0.28
MARGEM = 0.08
MAX_CHARS = 4000

def tokens(texto):
    texto = unicodedata.normalize("NFKD", texto.casefold())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return [t for t in re.findall(r"[a-z0-9]+", texto) if len(t) > 1 and t not in STOP]

def vetor(termos, idf):
    cont = Counter(t for t in termos if t in idf)
    v = {t: (1 + math.log(n)) * idf[t] for t, n in cont.items()}
    norma = math.sqrt(sum(x*x for x in v.values()))
    return {t: x/norma for t, x in v.items()} if norma else {}

class Triagem:
    def __init__(self, base=BASE):
        dados = json.loads(Path(base).read_text(encoding="utf-8"))
        self.acoes = dados["acoes"]
        self.exemplos = dados["exemplos"]
        docs = [tokens(x["texto"]) for x in self.exemplos]
        df = Counter(t for doc in docs for t in set(doc))
        self.idf = {t: 1+math.log((len(docs)+1)/(n+1)) for t, n in df.items()}
        self.vetores = [vetor(doc, self.idf) for doc in docs]

    def analisar(self, texto):
        if not isinstance(texto, str) or not texto.strip():
            raise ValueError("Informe um chamado não vazio.")
        if len(texto) > MAX_CHARS:
            raise ValueError(f"O limite é de {MAX_CHARS} caracteres.")
        termos = tokens(texto)
        v = vetor(termos, self.idf)
        # Similaridade máxima por categoria, para evitar votos por volume.
        melhores = {}
        for exemplo, doc in zip(self.exemplos, self.vetores):
            score = sum(x * doc.get(t, 0.0) for t, x in v.items())
            cat = exemplo["categoria"]
            if cat not in melhores or score > melhores[cat][0]:
                melhores[cat] = (score, sorted(set(v) & set(doc)))
        ranking = sorted(melhores.items(), key=lambda x: (-x[1][0], x[0]))
        cat, (score, evidencias) = ranking[0]
        segundo = ranking[1][1][0]
        cobertura = len(set(termos) & self.idf.keys()) / max(1, len(set(termos)))
        motivos = []
        if score < LIMIAR:
            motivos.append("similaridade baixa")
        if score - segundo < MARGEM:
            motivos.append("categorias próximas")
        if cobertura < 0.40:
            motivos.append("poucos termos conhecidos")
        revisao = bool(motivos)
        return {
            "categoria_sugerida": None if revisao else cat,
            "revisao_humana": revisao,
            "motivos": motivos,
            "similaridade": round(score, 3),
            "margem": round(score-segundo, 3),
            "cobertura_vocabulario": round(cobertura, 3),
            "termos_correspondentes": evidencias,
            "proximas_acoes": [
                "Solicitar detalhes do sintoma e contexto sem coletar senhas.",
                "Encaminhar a um atendente para confirmar a classificação."
            ] if revisao else self.acoes[cat],
            "observacao": "Similaridade textual, não probabilidade. Sugestão para revisão, sem executar ações."
        }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chamado", help="Descrição sintética, sem dados pessoais.")
    args = p.parse_args()
    try:
        print(json.dumps(Triagem().analisar(args.chamado), ensure_ascii=False, indent=2))
    except ValueError as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
