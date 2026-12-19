import json
import shutil

from deferbench.experiments.manifest import (
    ExperimentConfig,
    build_manifest,
    load_scenario,
    scenario_hash,
)


def test_manifest_records_scenario_version_and_hash():
    scenario_path = "scenarios/DB-001.json"
    scenario = load_scenario(scenario_path)

    config = ExperimentConfig(
        scenario_id=scenario["scenario_id"],
        scenario_version=scenario["scenario_version"],
    )

    manifest = build_manifest(
        config,
        run_id="test-run-001",
        scenario_path=scenario_path,
    )

    assert manifest["scenario"]["scenario_id"] == "DB-001"
    assert manifest["scenario"]["scenario_version"] == "0.1.0"
    assert manifest["scenario"]["scenario_sha256"] == scenario_hash(
        scenario_path
    )


def test_scenario_hash_changes_when_scenario_content_changes(tmp_path):
    original_path = "scenarios/DB-001.json"
    modified_path = tmp_path / "DB-001.json"

    shutil.copyfile(original_path, modified_path)

    original_hash = scenario_hash(modified_path)

    scenario = json.loads(modified_path.read_text(encoding="utf-8"))
    scenario["title"] = "Modified scenario title"

    modified_path.write_text(
        json.dumps(scenario, indent=2) + "\n",
        encoding="utf-8",
    )

    modified_hash = scenario_hash(modified_path)

    assert original_hash != modified_hash
