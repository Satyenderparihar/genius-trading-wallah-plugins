import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
index_path = root / "antigem-plugins.json"
index = json.loads(index_path.read_text(encoding="utf-8"))

for entry in index.get("plugins", []):
    m_path = root / entry["path"] / "manifest.json"
    if m_path.exists():
        m = json.loads(m_path.read_text(encoding="utf-8"))
        entry["version"] = m.get("version", entry.get("version", "1.0.0"))
        entry["name"] = m.get("name", entry.get("name", entry["id"]))
        entry["description"] = m.get("description", entry.get("description", ""))

index_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("Synced antigem-plugins.json!")
