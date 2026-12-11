"""Standard-library validation utility for bounded EdBytes scan outputs.

Reads a text scan output (read-only), extracts reported ports, states, and
service labels, and marks any missing or blank service label as 'unknown'
without inferring or inventing service names.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys


PORT_LINE_RE = re.compile(r"^(\d+/(?:tcp|udp))\s+([A-Za-z0-9|_-]+)(?:\s+(.*))?$")


@dataclass(frozen=True)
class PortEntry:
    """Single parsed port record from a bounded scan text file."""

    port: str
    state: str
    service: str
    service_missing: bool


def parse_scan_text(text: str) -> tuple[str | None, list[PortEntry]]:
    """Parse target line and port/state/service entries from scan output."""
    target: str | None = None
    entries: list[PortEntry] = []
    in_table = False

    for raw_line in text.splitlines():
        line = raw_line.rstrip("\r\n")
        stripped = line.strip()

        if stripped.startswith("Target:"):
            target = stripped.split("Target:", 1)[1].strip()
            continue

        if stripped.upper().startswith("PORT") and "STATE" in stripped.upper():
            in_table = True
            continue

        if not in_table:
            continue

        match = PORT_LINE_RE.match(stripped)
        if not match:
            continue

        port, state, raw_service = match.groups()
        service_clean = (raw_service or "").strip()
        if not service_clean:
            entries.append(
                PortEntry(
                    port=port,
                    state=state,
                    service="unknown",
                    service_missing=True,
                )
            )
        else:
            entries.append(
                PortEntry(
                    port=port,
                    state=state,
                    service=service_clean,
                    service_missing=False,
                )
            )

    return target, entries


def format_report(source: Path, target: str | None, entries: list[PortEntry]) -> str:
    """Format parsed port entries into a plain-text validation summary."""
    lines = [
        f"Source: {source.as_posix()}",
        f"Target: {target if target else 'unknown'}",
        f"Total ports parsed: {len(entries)}",
        "",
        f"{'PORT':<10} {'STATE':<8} {'SERVICE':<18} STATUS",
        "-" * 58,
    ]
    for entry in entries:
        status = "MISSING_LABEL -> treated as unknown" if entry.service_missing else "OK"
        lines.append(
            f"{entry.port:<10} {entry.state:<8} {entry.service:<18} {status}"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for validating a scan output file."""
    parser = argparse.ArgumentParser(
        description="Validate bounded scan output port, state, and service labels."
    )
    parser.add_argument("scan_file", type=Path, help="Path to scan output text file")
    args = parser.parse_args(argv)

    if not args.scan_file.is_file():
        print(f"ERROR: File not found: {args.scan_file}", file=sys.stderr)
        return 2

    content = args.scan_file.read_text(encoding="utf-8")
    target, entries = parse_scan_text(content)
    print(format_report(args.scan_file, target, entries))

    if not entries:
        print("\nValidation result: FAIL (no port entries found)")
        return 1

    missing_count = sum(1 for item in entries if item.service_missing)
    if missing_count > 0:
        print(
            f"\nValidation result: BOUNDARY_HANDLED ({missing_count} missing service "
            "label(s) recorded as 'unknown' without inventing a service name)"
        )
        return 0

    print("\nValidation result: PASS (all ports, states, and service labels parsed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

