"""Replace Studio's bundled OpenAI demo team with the generated Ollama team."""

from __future__ import annotations

import json
import sqlite3
import time
from pathlib import Path


ROOT = Path(__file__).parent
DATABASE = ROOT / ".studio-local" / "autogen04202.db"
TEAM_FILE = ROOT / "learning_coach_team.json"


def main() -> None:
    deadline = time.time() + 45
    while time.time() < deadline:
        if DATABASE.exists():
            with sqlite3.connect(DATABASE) as connection:
                team_count = connection.execute("SELECT COUNT(*) FROM team").fetchone()[0]
                if team_count:
                    break
        time.sleep(1)
    else:
        raise RuntimeError("Studio database/default team was not ready within 45 seconds.")

    local_team = json.loads(TEAM_FILE.read_text(encoding="utf-8"))
    local_team_json = json.dumps(local_team)

    with sqlite3.connect(DATABASE) as connection:
        rows = connection.execute("SELECT id, component FROM team").fetchall()
        replaced_ids: list[int] = []

        for team_id, component in rows:
            if (
                "autogen_ext.models.openai." in component
                or '"label": "RoundRobin Team"' in component
                or '"label": "LOCAL Ollama Learning Coach"' in component
            ):
                connection.execute(
                    "UPDATE team SET component = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                    (local_team_json, team_id),
                )
                connection.execute(
                    "UPDATE session SET name = ? WHERE team_id = ?",
                    ("LOCAL Ollama Learning Coach Session", team_id),
                )
                replaced_ids.append(team_id)

        if not replaced_ids:
            existing_local = any("autogen_ext.models.ollama." in component for _, component in rows)
            if not existing_local:
                connection.execute(
                    "INSERT INTO team (user_id, version, component) VALUES (?, ?, ?)",
                    ("guestuser@gmail.com", "0.0.1", local_team_json),
                )

        connection.commit()

    print("Studio database is configured with the LOCAL Ollama Learning Coach.")
    if replaced_ids:
        print(f"Replaced bundled OpenAI team IDs: {replaced_ids}")


if __name__ == "__main__":
    main()
