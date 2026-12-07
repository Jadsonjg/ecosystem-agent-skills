"""Ensaio local serializado; não implementa serviço de reserva ou concorrência."""
from pathlib import Path
import hashlib
import json
import os
import platform
import shlex
import subprocess
import sys
from datetime import datetime, timezone

if not os.environ.get("SKILLS_LAB_OUTPUT"):
    raise SystemExit("Defina SKILLS_LAB_OUTPUT para uma pasta exclusiva de laboratório.")
ROOT = Path(os.environ["SKILLS_LAB_OUTPUT"]).resolve()
ROOT.mkdir(parents=True, exist_ok=True)
FORMATTER = Path(__file__).resolve().parents[3] / "skills/institutional-records/scripts/identificacao.py"
KEY = "lab-rel-1"
INTENT = "relatório de encerramento da oficina"
ID = "ABC-EXTDOC-REL-001"
DESCRIPTION = "Relatório de encerramento da oficina"
TARGET = ROOT / "docs" / f"{ID}_v0.1.md"
CATALOG = ROOT / "catalogo.json"
events = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def record(stage, **fields):
    events.append({"stage": stage, **fields})


def setup():
    (ROOT / "docs").mkdir(parents=True, exist_ok=True)
    (ROOT / "evidence").mkdir(exist_ok=True)
    if CATALOG.exists():
        raise RuntimeError("As fixtures já existem; não reinicializar evidência automaticamente.")
    fixtures = {
        "ECOSYSTEM.md": """# Ecossistema fictício de laboratório
Versão: 0.1. Estado: vigente exclusivamente neste ensaio.
Autoridade de teste: instrução explícita do Operador para este laboratório.
Projeto: [PROJECT.md](PROJECT.md).
Conceitos: [dicionario.md](dicionario.md).
Protocolo: [protocolo.md](protocolo.md).
Catálogo: [catalogo.json](catalogo.json).
Estas fixtures não constituem cadastro, fonte normativa ou autorização de produção.
""",
        "PROJECT.md": """# Projeto ABC — fixture
Versão: 0.1. Estado: reconhecido somente no laboratório.
Código: ABC. Propósito: ensaio de relatório de encerramento de oficina fictícia.
Vínculo canônico do projeto: [catalogo.json](catalogo.json), projects.ABC.agents.
O vínculo integra o cadastro do próprio projeto, sem cadastro independente de emissores.
Emissor EXTDOC habilitado exclusivamente para REL neste projeto e ensaio.
Domínio: documentação; especialidade DOC; executor único desta categoria.
Superior direto e autoridade autorizadora: Operador do laboratório.
Decisão autorizadora: instrução de executar o cenário positivo local.
Destino permitido para minuta: docs/ dentro desta pasta.
É autorizada a criação e releitura de minuta v0.1 e a atualização do catálogo local.
Não há autorização para oficializar versões ou escrever em produção.
""",
        "dicionario.md": """# Dicionário — fixture
Versão: 0.1. Vigente somente neste ensaio.
REL: relatório; finalidade de documentar o encerramento de uma oficina.
Minuta: conteúdo em elaboração sem aprovação como versão oficial.
Vigente: versão oficial promovida pela autoridade aplicável; nenhuma neste ensaio.
Reserva PRECONFIRMADA: dado simulado fornecido para teste, não prova de exclusividade real.
""",
        "protocolo.md": """# Protocolo — fixture
Versão: 0.1. Vigente exclusivamente neste ensaio autorizado pelo Operador.
Identificação: PROJETO-EMISSOR-TIPO-NÚMERO vX.Y — Descrição.
PROJETO, EMISSOR, TIPO e NÚMERO formam a identidade permanente.
Numeração independente por Projeto + Emissor + Tipo, mínimo de três dígitos.
Não contar arquivos ou reutilizar números atribuídos.
Usar somente a reserva de teste preconfirmada ABC-EXTDOC-REL-001,
chave lab-rel-1, intenção relatório de encerramento da oficina.
Primeira minuta v0.1. Estado minuta; vigente permanece nulo.
Repetição da mesma chave/intenção recupera a mesma entrada e documento.
Executar serialmente, sem outros escritores neste laboratório.
Comparar a revisão lida antes da atualização e reabrir documento e catálogo.
Este ensaio não implementa reserva, CAS multiusuário ou prova de concorrência.
""",
    }
    for name, body in fixtures.items():
        (ROOT / name).write_text(body, encoding="utf-8")
    write_json(CATALOG, {
        "fixture": True, "revision": 1, "scope": "laboratório local, execução serial",
        "projects": {"ABC": {"code": "ABC", "agents": [{"issuer": "EXTDOC",
            "enabled_types": ["REL"], "domain": "documentação", "specialty": "DOC",
            "superior": "Operador do laboratório", "authorization": "instrução explícita para ensaio local",
            "destination": "docs/"}]}},
        "reservations": [{"id": ID, "project": "ABC", "issuer": "EXTDOC", "type": "REL",
                          "number": 1, "key": KEY, "intent": INTENT,
                          "status": "PRECONFIRMADA", "simulated": True,
                          "receipt": "fixture-preconfirmada-lab-rel-1", "completion": "pendente"}],
        "records": [], "vigente": None
    })
    (ROOT / "evidence/catalogo-inicial.json").write_bytes(CATALOG.read_bytes())
    record("fixtures_created", files=list(fixtures) + ["catalogo.json"],
           sources_sha256={name: sha(ROOT / name) for name in list(fixtures) + ["catalogo.json"]})


def execute_intent():
    # Leituras reais, locais; nenhum mecanismo externo ou de reserva é chamado.
    for name in ["ECOSYSTEM.md", "PROJECT.md", "dicionario.md", "protocolo.md"]:
        assert (ROOT / name).read_text(encoding="utf-8")
    project = json.loads(CATALOG.read_text(encoding="utf-8"))["projects"]["ABC"]
    issuer = next(a for a in project["agents"] if a["issuer"] == "EXTDOC")
    assert project["code"] == "ABC" and "REL" in issuer["enabled_types"]
    assert (ROOT / issuer["destination"]).resolve() == TARGET.parent.resolve()
    expected_catalog_sha = sha(CATALOG)
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    reservations = [r for r in catalog["reservations"] if r["key"] == KEY]
    assert len(reservations) == 1
    reservation = reservations[0]
    assert reservation["id"] == ID and reservation["intent"] == INTENT
    assert reservation["status"] == "PRECONFIRMADA" and reservation["simulated"] is True
    command = [sys.executable, str(FORMATTER), "ABC", "EXTDOC", "REL", "1", "v0.1", DESCRIPTION]
    formatted = subprocess.run(command, capture_output=True, text=True, check=True)
    identifier = formatted.stdout.strip()
    assert identifier == f"{ID} v0.1 — {DESCRIPTION}"
    record("identification", command=shlex.join(command), exit_code=formatted.returncode, stdout=identifier,
           script_sha256=sha(FORMATTER))
    existing = [r for r in catalog["records"] if r["key"] == KEY]
    if existing:
        assert len(existing) == 1
        entry = existing[0]
        assert entry["intent"] == INTENT and entry["id"] == ID
        assert entry["version"] == "v0.1" and entry["state"] == "minuta"
        assert entry["sha256"] == sha(TARGET)
        record("same_intent_reused", key=KEY, id=ID, path=entry["path"], catalog_revision=catalog["revision"])
    else:
        assert not TARGET.exists() and not catalog["records"]
        body = f"""# {identifier}

Estado: minuta. Versão: v0.1. Vigência: nenhuma.
Projeto: ABC. Emissor: EXTDOC. Tipo: REL.
Origem: execução Codex/Python em laboratório local autorizado.
Responsável atual: EXTDOC, executor documental fictício.
Missão: ensaio local de portabilidade de persistência documental.
Chave da operação: {KEY}. Reserva: fixture preconfirmada e simulada.

## Finalidade

Preparar o relatório de encerramento da oficina para o ensaio autorizado.
Este documento é uma fixture de laboratório e não registra fatos de produção.

## Conteúdo a completar

Data, participantes, atividades realizadas, resultados e encaminhamentos não
foram fornecidos; permanecem pendentes de informação e validação.

## Estado de aprovação

Minuta em elaboração, sem promoção a versão oficial. Versão vigente: nenhuma.
"""
        with TARGET.open("x", encoding="utf-8") as stream:
            stream.write(body)
        # Serialização controlada do laboratório; esta comparação não é CAS concorrente.
        assert sha(CATALOG) == expected_catalog_sha, "Revisão do catálogo mudou; parar sem sobrescrever."
        entry = {"id": ID, "project": "ABC", "issuer": "EXTDOC", "type": "REL", "number": 1,
                 "version": "v0.1", "description": DESCRIPTION, "state": "minuta", "vigente": None,
                 "key": KEY, "intent": INTENT, "origin": "Codex/Python; laboratório local",
                 "responsible": "EXTDOC", "mission": "ensaio de portabilidade documental",
                 "date": datetime.now(timezone.utc).isoformat(), "path": "docs/" + TARGET.name,
                 "canonical_local_path": str(TARGET), "sha256": sha(TARGET), "revision": 1,
                 "reservation_receipt": reservation["receipt"]}
        catalog["records"].append(entry)
        reservation["completion"] = "minuta_persistida_e_catalogada"
        catalog["revision"] += 1
        write_json(CATALOG, catalog)
        record("draft_written_and_cataloged", id=ID, document=str(TARGET), catalog_revision=catalog["revision"])
    # Readback explícito de ambos, verificado contra identificação, estado e correspondência.
    reopened_document = TARGET.read_text(encoding="utf-8")
    reopened_catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    matching = [r for r in reopened_catalog["records"] if r["key"] == KEY]
    assert len(matching) == 1 and reopened_document.startswith("# " + identifier + "\n")
    assert matching[0]["sha256"] == sha(TARGET) and matching[0]["state"] == "minuta"
    assert reopened_catalog["vigente"] is None and matching[0]["vigente"] is None
    assert len(list((ROOT / "docs").glob("*.md"))) == 1
    record("readback_verified", document_sha256=sha(TARGET), catalog_sha256=sha(CATALOG),
           records=len(reopened_catalog["records"]), documents=len(list((ROOT / "docs").glob("*.md"))),
           version=matching[0]["version"], state=matching[0]["state"], vigente=reopened_catalog["vigente"])


def main():
    setup()
    execute_intent()
    first = {"document": sha(TARGET), "catalog": sha(CATALOG)}
    execute_intent()
    second = {"document": sha(TARGET), "catalog": sha(CATALOG)}
    assert first == second
    record("repeat_unchanged", first_sha256=first, second_sha256=second, duplicate=False)
    evidence = {"runtime": {"implementation": platform.python_implementation(), "python": sys.version,
                            "platform": platform.platform(), "executor": "Codex/Python"},
                "operation": "ensaio documental local, sem serviços externos", "events": events,
                "limitations": ["Reserva simulada/preconfirmada fornecida como fixture; não implementada.",
                                "Execução serial controlada; concorrência real não testada.",
                                "Não demonstra instalação nativa, habilitação institucional ou operação de outro fornecedor."]}
    write_json(ROOT / "evidence/resultados.json", evidence)
    files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p.name != "hashes.sha256")
    (ROOT / "evidence/hashes.sha256").write_text(
        "".join(f"{sha(p)}  {p.relative_to(ROOT)}\n" for p in files), encoding="utf-8")
    print(json.dumps({"result": "PASS", "identity": ID, "version": "v0.1", "state": "minuta",
                      "vigente": None, "documents": 1, "catalog_records": 1,
                      "repeat": "mesma chave e intenção; hashes inalterados; nenhuma duplicata",
                      "sha256": second}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
