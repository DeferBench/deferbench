"""Persist and verify experiment run artifacts."""

import hashlib
import json
from pathlib import Path

from deferbench.experiments.runner import RunResult


def file_checksum(file_path: Path) -> str:
    """Return the SHA-256 checksum of a file."""

    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def save_run(
    result: RunResult,
    output_root: str | Path = "results/runs",
) -> Path:
    """Save one experiment run and its integrity checksums."""

    run_directory = Path(output_root) / result.run_id
    run_directory.mkdir(parents=True, exist_ok=False)

    files = {
        "manifest.json": result.manifest,
        "events.json": result.events,
        "metrics.json": result.metrics,
        "final_state.json": result.final_state,
    }

    for filename, data in files.items():
        file_path = run_directory / filename
        file_path.write_text(
            json.dumps(data, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    checksums = {
        filename: file_checksum(run_directory / filename)
        for filename in files
    }

    integrity_path = run_directory / "integrity.json"
    integrity_path.write_text(
        json.dumps(checksums, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    return run_directory


def verify_run(run_directory: str | Path) -> dict[str, bool]:
    """Check whether saved run files match their recorded checksums."""

    run_directory = Path(run_directory)

    integrity_path = run_directory / "integrity.json"
    checksums = json.loads(integrity_path.read_text(encoding="utf-8"))

    return {
        filename: (
            (run_directory / filename).is_file()
            and file_checksum(run_directory / filename) == expected_checksum
        )
        for filename, expected_checksum in checksums.items()
    }
