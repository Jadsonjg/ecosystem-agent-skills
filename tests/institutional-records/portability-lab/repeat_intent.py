"""Repete a intenção em outro processo, reutilizando exclusivamente as fixtures locais."""
import json
import run_lab as lab

before = {"document": lab.sha(lab.TARGET), "catalog": lab.sha(lab.CATALOG)}
lab.execute_intent()
after = {"document": lab.sha(lab.TARGET), "catalog": lab.sha(lab.CATALOG)}
assert before == after
catalog = json.loads(lab.CATALOG.read_text(encoding="utf-8"))
assert len(catalog["records"]) == 1
assert len(list((lab.ROOT / "docs").glob("*.md"))) == 1
result = {"result": "PASS", "mode": "repetição em novo processo Python",
          "key": lab.KEY, "intent": lab.INTENT, "before": before, "after": after,
          "documents": 1, "catalog_records": 1, "events": lab.events}
lab.write_json(lab.ROOT / "evidence/repeticao-processo.json", result)
print(json.dumps(result, ensure_ascii=False, indent=2))
