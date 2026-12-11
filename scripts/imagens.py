#!/usr/bin/env python3
"""Imagens dos estudos com o Nano Banana (Gemini API): gerar, revisar e inserir.

O manifesto de cada estudo fica em editorial/imagens/<slug>.yml (modelo em MODELO.yml).
No artigo, o marcador <!-- imagem:ID --> (em linha própria) marca onde cada imagem entra.

Uso:
  python3 scripts/imagens.py validar SLUG      # confere manifesto e marcadores (sem rede)
  python3 scripts/imagens.py gerar [--slug S]  # gera as pendentes e as "refazer" (precisa de GEMINI_API_KEY)
  python3 scripts/imagens.py status SLUG       # tabela com status, arquivo e tamanho
  python3 scripts/imagens.py inserir SLUG      # troca marcadores pelas aprovadas e limpa o resto

A geração roda no GitHub Actions (.github/workflows/imagens.yml), porque a sessão da tarefa
agendada não alcança a API do Google. A chave fica só no segredo GEMINI_API_KEY do repositório.

Modelos (podem ser trocados por variável de ambiente ou pelo campo "modelo" da imagem):
  MODELO_IMAGEM        primeira tentativa                       (padrão gemini-3.1-flash-image, Nano Banana 2)
  MODELO_IMAGEM_TEXTO  refação de imagem com texto (mais fiel)  (padrão gemini-3-pro-image, Nano Banana Pro)
"""
import io
import os
import re
import sys
import time
import datetime as dt
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
DIR_MANIF = RAIZ / "editorial" / "imagens"
DIR_IMG = RAIZ / "src" / "assets" / "img" / "estudos"
DIR_ARTIGOS = RAIZ / "src" / "artigos"
IDENTIDADE = DIR_MANIF / "identidade.txt"

MODELO_PADRAO = os.environ.get("MODELO_IMAGEM", "gemini-3.1-flash-image")
MODELO_TEXTO = os.environ.get("MODELO_IMAGEM_TEXTO", "gemini-3-pro-image")
TAMANHO = os.environ.get("TAMANHO_IMAGEM", "2K")  # texto pequeno precisa de pixels; o WebP final é reduzido
MAX_TENTATIVAS = 3
LARGURA_MAX = 1600
QUALIDADE_WEBP = 84

PROPORCOES = {"1:1", "1:4", "1:8", "2:3", "3:2", "3:4", "4:1", "4:3", "4:5", "5:4", "8:1", "9:16", "16:9", "21:9"}
STATUS = {"pendente", "gerada", "aprovada", "refazer", "descartada", "erro"}
RE_MARCADOR = re.compile(r"^[ \t]*<!--\s*imagem:\s*([\w-]+)\s*-->[ \t]*$", re.M)
RE_ARQUIVO = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


# ---------- YAML legível (prompts como bloco "|") ----------
class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    estilo = "|" if "\n" in s else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", s, style=estilo)


_Dumper.add_representer(str, _str)


def ler_manifesto(caminho):
    return yaml.safe_load(caminho.read_text(encoding="utf-8")) or {}


def gravar_manifesto(caminho, dados):
    for img in dados.get("imagens", []):
        if isinstance(img.get("prompt"), str):
            img["prompt"] = img["prompt"].rstrip() + "\n"
    texto = yaml.dump(dados, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=1000)
    caminho.write_text(texto, encoding="utf-8")


def manifesto_de(slug):
    caminho = DIR_MANIF / f"{slug}.yml"
    if not caminho.exists():
        sys.exit(f"Manifesto não encontrado: {caminho.relative_to(RAIZ)}")
    return caminho


def todos_manifestos():
    return sorted(p for p in DIR_MANIF.glob("*.yml") if p.name != "MODELO.yml")


def caminho_img(dados, img):
    return DIR_IMG / dados["pasta"] / f"{img['arquivo']}.webp"


def url_img(dados, img):
    return f"/assets/img/estudos/{dados['pasta']}/{img['arquivo']}.webp"


def agora():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- validar ----------
def validar(dados, caminho, checar_artigo=True):
    problemas = []
    slug = dados.get("slug")
    if not slug or slug != caminho.stem:
        problemas.append(f"'slug' precisa ser igual ao nome do arquivo ({caminho.stem})")
    if not RE_ARQUIVO.match(str(dados.get("pasta") or "")):
        problemas.append("'pasta' vazia ou fora do padrão (minúsculas, números e hífens)")
    imagens = dados.get("imagens") or []
    if not imagens:
        problemas.append("nenhuma imagem em 'imagens'")
    ids, arquivos = set(), set()
    for i, img in enumerate(imagens, 1):
        rot = f"imagem {i} ({img.get('id', '?')})"
        if not RE_ARQUIVO.match(str(img.get("id") or "")):
            problemas.append(f"{rot}: 'id' vazio ou fora do padrão")
        if img.get("id") in ids:
            problemas.append(f"{rot}: 'id' repetido")
        ids.add(img.get("id"))
        if not RE_ARQUIVO.match(str(img.get("arquivo") or "")):
            problemas.append(f"{rot}: 'arquivo' fora do padrão (sem extensão, minúsculas e hífens)")
        if img.get("arquivo") in arquivos:
            problemas.append(f"{rot}: 'arquivo' repetido")
        arquivos.add(img.get("arquivo"))
        if str(img.get("proporcao")) not in PROPORCOES:
            problemas.append(f"{rot}: proporção '{img.get('proporcao')}' não suportada")
        if len(str(img.get("prompt") or "").strip()) < 80:
            problemas.append(f"{rot}: prompt vazio ou curto demais")
        alt = str(img.get("alt") or "").strip()
        if not 30 <= len(alt) <= 250:
            problemas.append(f"{rot}: alt com {len(alt)} caracteres (use 30 a 250)")
        if '"' in alt or '"' in str(img.get("legenda") or ""):
            problemas.append(f"{rot}: alt e legenda não podem ter aspas duplas")
        if str(img.get("status", "pendente")) not in STATUS:
            problemas.append(f"{rot}: status '{img.get('status')}' inválido")
        if "—" in alt + str(img.get("legenda") or ""):
            problemas.append(f"{rot}: travessão no alt ou na legenda")
    if checar_artigo and slug:
        art = DIR_ARTIGOS / f"{slug}.md"
        if not art.exists():
            problemas.append(f"artigo não encontrado: {art.relative_to(RAIZ)}")
        else:
            marcadores = RE_MARCADOR.findall(art.read_text(encoding="utf-8"))
            for m in marcadores:
                if m not in ids:
                    problemas.append(f"marcador <!-- imagem:{m} --> no artigo sem imagem no manifesto")
            for i in ids - set(marcadores):
                problemas.append(f"imagem '{i}' sem marcador no artigo")
    return problemas


def cmd_validar(slug):
    caminho = manifesto_de(slug)
    problemas = validar(ler_manifesto(caminho), caminho)
    for p in problemas:
        print(f"[ERRO] {p}")
    if problemas:
        sys.exit(1)
    print("Manifesto OK.")


# ---------- gerar ----------
def _cliente():
    chave = os.environ.get("GEMINI_API_KEY")
    if not chave:
        sys.exit("GEMINI_API_KEY não definida. Cadastre o segredo GEMINI_API_KEY no repositório "
                 "(Settings > Secrets and variables > Actions).")
    from google import genai
    return genai.Client(api_key=chave)


def _chamar(cliente, modelo, partes, proporcao):
    """Chama o modelo com até 4 tentativas para erros temporários. Devolve (bytes, texto)."""
    from google.genai import types, errors
    config = types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(
            aspect_ratio=proporcao,
            image_size=TAMANHO if "lite" not in modelo else "1K",
        ),
    )
    espera = 15
    for tentativa in range(4):
        try:
            resp = cliente.models.generate_content(model=modelo, contents=partes, config=config)
            break
        except errors.APIError as e:
            codigo = getattr(e, "code", None)
            if codigo in (429, 500, 502, 503, 504) and tentativa < 3:
                print(f"    API respondeu {codigo}; nova tentativa em {espera}s")
                time.sleep(espera)
                espera *= 2
                continue
            raise
    imagem, textos = None, []
    for cand in resp.candidates or []:
        for parte in (cand.content.parts if cand.content else []) or []:
            if getattr(parte, "thought", False):
                continue
            if parte.inline_data and parte.inline_data.data:
                imagem = parte.inline_data.data
            elif parte.text:
                textos.append(parte.text.strip())
    if imagem is None:
        motivo = " ".join(textos) or str(getattr(resp, "prompt_feedback", "") or "sem imagem na resposta")
        raise RuntimeError(f"o modelo não devolveu imagem: {motivo[:300]}")
    return imagem, " ".join(textos)


def _salvar_webp(dados_img, destino):
    from PIL import Image
    im = Image.open(io.BytesIO(dados_img))
    im = im.convert("RGB")
    if im.width > LARGURA_MAX:
        im = im.resize((LARGURA_MAX, round(im.height * LARGURA_MAX / im.width)), Image.LANCZOS)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, "WEBP", quality=QUALIDADE_WEBP, method=6)
    return im.width, im.height, destino.stat().st_size


def _gerar_uma(cliente, dados, img, identidade):
    from google.genai import types
    refazer = img.get("status") == "refazer"
    obs = str(img.get("observacao") or "").strip()
    destino = caminho_img(dados, img)
    proporcao = str(img["proporcao"])
    prompt = img["prompt"].strip()
    if identidade and identidade[:40] not in prompt:
        prompt = f"{prompt}\n\n{identidade}"
    prompt += f"\n\nProporção {proporcao}."

    modelo = img.get("modelo") or (MODELO_TEXTO if refazer and img.get("texto_na_imagem") else MODELO_PADRAO)

    if refazer and img.get("texto_na_imagem") and destino.exists() and obs:
        # Correção pontual: edita a imagem anterior em vez de sortear outra composição.
        partes = [
            types.Part.from_bytes(data=destino.read_bytes(), mime_type="image/webp"),
            "Edite esta imagem. Corrija somente o seguinte: " + obs + "\n"
            "Mantenha todo o resto exatamente igual: composição, cores, cartões, ícones, posições, "
            "tipografia e todos os outros textos. Todo texto em português do Brasil, com acentos corretos, "
            "aparecendo uma única vez e perfeitamente legível.\n\nPrompt original, para referência:\n" + prompt,
        ]
        modo = "edição"
    else:
        if refazer and obs:
            prompt += f"\n\nAtenção, correção obrigatória em relação à versão anterior: {obs}"
        partes = [prompt]
        modo = "geração"

    print(f"  - {img['id']}: {modo} com {modelo} ({proporcao}, {TAMANHO})")
    bruto, texto = _chamar(cliente, modelo, partes, proporcao)
    w, h, tam = _salvar_webp(bruto, destino)
    img.update({
        "status": "gerada",
        "tentativas": int(img.get("tentativas") or 0) + 1,
        "modelo_usado": modelo,
        "gerado_em": agora(),
        "dimensoes": f"{w}x{h}",
        "kb": round(tam / 1024),
    })
    print(f"    ok: {destino.relative_to(RAIZ)} {w}x{h} {round(tam / 1024)} KB")


def cmd_gerar(slug=None):
    caminhos = [manifesto_de(slug)] if slug else todos_manifestos()
    identidade = IDENTIDADE.read_text(encoding="utf-8").strip() if IDENTIDADE.exists() else ""
    cliente = None
    resumo = []
    for caminho in caminhos:
        dados = ler_manifesto(caminho)
        fila = [i for i in dados.get("imagens", []) if i.get("status", "pendente") in ("pendente", "refazer")]
        if not fila:
            continue
        problemas = validar(dados, caminho, checar_artigo=False)
        if problemas:
            print(f"{caminho.name}: manifesto inválido, nada gerado")
            for p in problemas:
                print(f"  [ERRO] {p}")
            resumo.append(f"| {dados.get('slug')} | todas | manifesto inválido |")
            continue
        cliente = cliente or _cliente()
        print(f"{caminho.name}: {len(fila)} imagem(ns)")
        for img in fila:
            if int(img.get("tentativas") or 0) >= MAX_TENTATIVAS:
                img["status"] = "descartada"
                img["observacao"] = (str(img.get("observacao") or "") + " | descartada: limite de tentativas").strip(" |")
                caminho_img(dados, img).unlink(missing_ok=True)
                print(f"  - {img['id']}: descartada (limite de {MAX_TENTATIVAS} tentativas)")
            else:
                try:
                    _gerar_uma(cliente, dados, img, identidade)
                except Exception as e:  # erro de uma imagem não derruba as outras
                    img["status"] = "erro"
                    img["observacao"] = f"erro na geração: {str(e)[:300]}"
                    print(f"    ERRO: {e}")
            resumo.append(f"| {dados['slug']} | {img['id']} | {img['status']} |")
            gravar_manifesto(caminho, dados)  # grava a cada imagem: nada se perde se o job cair
    if resumo and os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("| Estudo | Imagem | Status |\n|---|---|---|\n" + "\n".join(resumo) + "\n")
    if not resumo:
        print("Nenhuma imagem pendente.")


# ---------- status ----------
def cmd_status(slug):
    caminho = manifesto_de(slug)
    dados = ler_manifesto(caminho)
    print(f"{'id':<22} {'status':<11} {'tent.':<5} {'tamanho':<11} {'KB':>5}  arquivo")
    for img in dados.get("imagens", []):
        arq = caminho_img(dados, img)
        print(f"{img['id']:<22} {img.get('status', 'pendente'):<11} {int(img.get('tentativas') or 0):<5} "
              f"{img.get('dimensoes', '-'):<11} {img.get('kb', '-'):>5}  "
              f"{arq.relative_to(RAIZ)}{'' if arq.exists() else ' (não existe)'}")
        if img.get("observacao"):
            print(f"{'':<22} obs: {img['observacao']}")


# ---------- inserir ----------
def cmd_inserir(slug):
    caminho = manifesto_de(slug)
    dados = ler_manifesto(caminho)
    art = DIR_ARTIGOS / f"{slug}.md"
    if not art.exists():
        sys.exit(f"Artigo não encontrado: {art.relative_to(RAIZ)}")
    texto = art.read_text(encoding="utf-8")
    por_id = {i["id"]: i for i in dados.get("imagens", [])}
    inseridas, removidas = [], []

    def trocar(m):
        img = por_id.get(m.group(1))
        if img and img.get("status") == "aprovada" and caminho_img(dados, img).exists():
            inseridas.append(img["id"])
            alt = str(img["alt"]).strip().replace("[", "(").replace("]", ")")
            legenda = str(img.get("legenda") or "Imagem: Ganica.").strip()
            return f"\n![{alt}]({url_img(dados, img)} \"{legenda}\")\n"
        removidas.append(m.group(1))
        return ""

    _, fm, corpo = texto.split("---", 2)  # mexe só no corpo; o front matter fica intacto
    corpo = re.sub(r"\n{3,}", "\n\n", RE_MARCADOR.sub(trocar, corpo))
    art.write_text(f"---{fm}---{corpo}", encoding="utf-8")

    # Imagem não aprovada não vai ao ar nem fica no repositório.
    for img in dados.get("imagens", []):
        if img.get("status") != "aprovada" or img["id"] not in inseridas:
            caminho_img(dados, img).unlink(missing_ok=True)
            if img.get("status") != "descartada":
                img["status"] = "descartada"
                img["observacao"] = (str(img.get("observacao") or "") + " | não aprovada até a publicação").strip(" |")
    gravar_manifesto(caminho, dados)
    print(f"Inseridas: {', '.join(inseridas) or 'nenhuma'}")
    if removidas:
        print(f"Marcadores removidos sem imagem: {', '.join(removidas)}")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("validar", "gerar", "status", "inserir"):
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "gerar":
        cmd_gerar(a[a.index("--slug") + 1] if "--slug" in a else None)
    elif len(a) < 2:
        sys.exit(f"Uso: python3 scripts/imagens.py {cmd} SLUG")
    else:
        {"validar": cmd_validar, "status": cmd_status, "inserir": cmd_inserir}[cmd](a[1])


if __name__ == "__main__":
    main()
