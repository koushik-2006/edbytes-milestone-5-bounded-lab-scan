# EdBytes Milestone 5 – Bounded Lab Scan Analysis (`edbytes-milestone-5-bounded-lab-scan`)

EdBytes Cybersecurity Internship – Milestone 5: Synthetic localhost scan interpretation, port-state analysis, defensive security recommendations, and testing documentation.

**Direct link to final report (relative path):** [`report/scan-interpretation-report.md`](report/scan-interpretation-report.md)

---

## EdBytes Internship Details

- **Program:** EdBytes Cybersecurity Internship
- **Milestone:** Milestone 5 of 5 – Read a bounded lab scan (`TASK-CS-04`)
- **Starter Revision:** `beginner-20261028`
- **Official Starter Pack:** Preserved untouched inside [`official-starter/`](official-starter/)

---

## Milestone 5 Objective

Interpret the supplied synthetic localhost scan (`official-starter/synthetic-scan.txt`) accurately using clear cybersecurity terminology, explain open and closed port states without claiming unverified vulnerabilities, recommend practical defensive checks, and verify interpretation handling through ordinary and boundary test cases.

---

## Project Overview

This repository provides a complete, mentor-reviewable submission for Milestone 5. It preserves the official EdBytes starter pack unmodified, delivers a structured scan-interpretation report in [`report/scan-interpretation-report.md`](report/scan-interpretation-report.md), and includes a Python 3 standard-library validation utility ([`testing/validate_scan.py`](testing/validate_scan.py)) tested against both the official synthetic fixture and a separate boundary dummy sample ([`testing/TESTING.md`](testing/TESTING.md)).

---

## Scope and Ethical Considerations

- **Bounded synthetic data only:** All analysis is strictly limited to the official synthetic loopback fixture (`127.0.0.1`) in [`official-starter/synthetic-scan.txt`](official-starter/synthetic-scan.txt) (`SYNTHETIC teaching fixture; no scan was executed`).
- **No live scanning performed:** No public IP addresses, college networks, third-party systems, or other people's devices were scanned. The optional local stretch in `official-starter/LOCAL-SCAN-OPTION.md` was intentionally skipped.
- **Official files preserved:** All original files in `official-starter/` remain untouched.
- **Evidence-only reporting:** This project makes no claim that the represented host is vulnerable based solely on an open port or illustrative service label.

---

## Scan Observations Summary

From [`official-starter/synthetic-scan.txt`](official-starter/synthetic-scan.txt) (`Target: loopback-only practice example 127.0.0.1`):

| Port | State | Exact Reported Service Label | Meaning |
|---|---|---|---|
| `22/tcp` | `closed` | `ssh` | Reachable TCP port on `127.0.0.1`; no SSH service is currently listening. |
| `80/tcp` | `closed` | `http` | Reachable TCP port on `127.0.0.1`; no HTTP service is currently listening. |
| `8765/tcp` | `open` | `training-http` | An application is listening on loopback port `8765`, labelled illustratively as `training-http`. |

An open port (`8765/tcp`) or illustrative service label/banner (`training-http`) does **not** prove a vulnerability. Confirming risk requires authorised inspection of the actual software, exact version, configuration, and vendor security advisories.

---

## Defensive Recommendations

1. **Intended service exposure verification:** Confirm whether `8765/tcp` (`training-http`) is required, verify it binds strictly to `127.0.0.1` rather than `0.0.0.0`, restrict access with host firewall rules, or stop/disable it if unused.
2. **Vendor patch status verification:** Identify the actual software product and exact version from authorised host/package records (never rely on scan labels alone), check official vendor security advisories, and apply supported updates.
3. **Supporting hygiene:** Run intentional services under least-privilege accounts with secure configuration defaults, and periodically audit local listening sockets so `22/tcp` and `80/tcp` remain closed unless required.

---

## Repository Structure

```text
edbytes-milestone-5-bounded-lab-scan/
├── README.md
├── LICENSE.txt
├── .gitignore
├── official-starter/
│   ├── START-HERE.md
│   ├── synthetic-scan.txt
│   ├── PASS-CHECKLIST.md
│   ├── EXAMPLE-OUTPUT.md
│   ├── LOCAL-SCAN-OPTION.md
│   ├── guide.md
│   ├── capture-notes.md
│   ├── fictional-messages.md
│   ├── hash-demo.py
│   ├── synthetic.pcap
│   └── LICENSE.txt
├── report/
│   └── scan-interpretation-report.md
└── testing/
    ├── TESTING.md
    ├── validate_scan.py
    └── dummy-scan-missing-service.txt
```

---

## Testing Summary

Both required test cases were executed with [`testing/validate_scan.py`](testing/validate_scan.py) and documented in [`testing/TESTING.md`](testing/TESTING.md):

- **Test Case 1 – Ordinary Case (`official-starter/synthetic-scan.txt`):** **PASS.** Parsed all 3 ports (`22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`) accurately without modifying the original file.
- **Test Case 2 – Boundary / Failure Case (`testing/dummy-scan-missing-service.txt`):** **PASS.** On a separate dummy copy where the service label for `8765/tcp open` was removed, the validator flagged the missing field and recorded the service as `unknown` (`MISSING_LABEL -> treated as unknown`) without inventing a service name.

Re-run both tests locally:

```powershell
python testing/validate_scan.py official-starter/synthetic-scan.txt
python testing/validate_scan.py testing/dummy-scan-missing-service.txt
```

---

## How to Access the Report

- Open the final scan-interpretation report directly at [`report/scan-interpretation-report.md`](report/scan-interpretation-report.md).
- Inspect the unmodified official scan output at [`official-starter/synthetic-scan.txt`](official-starter/synthetic-scan.txt).
- Review executed test records and scripts in [`testing/TESTING.md`](testing/TESTING.md).

---

## Completion Checklist

- [x] Read the documented loopback-only example.
- [x] List all actual open and closed ports.
- [x] Include the exact reported service labels.
- [x] Explain that an open port or banner does not prove a vulnerability.
- [x] Suggest at least two defensive checks.
- [x] Complete an ordinary test.
- [x] Complete a relevant boundary or failure test using dummy data.
- [x] Explain what was changed.
- [x] Explain one thing learned.
- [x] Provide one complete scan-interpretation report.
- [x] Verify the report is readable and contains no unfinished placeholders.
- [x] Verify all repository documentation links.
- [x] Preserve the official starter files.

*Optional stretch (`official-starter/LOCAL-SCAN-OPTION.md` live loopback scan): Skipped (optional and not required for completion).*

---

## License

See [`LICENSE.txt`](LICENSE.txt) and [`official-starter/LICENSE.txt`](official-starter/LICENSE.txt). Official EdBytes starter assets are provided under **CC0 1.0**.
