# Testing Documentation – EdBytes Milestone 5

This document records the tests actually performed for **EdBytes Cybersecurity Internship – Milestone 5 (Read a bounded lab scan)** using only the official synthetic localhost scan (`official-starter/synthetic-scan.txt`) and a separate harmless dummy copy (`testing/dummy-scan-missing-service.txt`).

- **No live network scanning was performed.**
- **No public IPs, college networks, third-party hosts, or external devices were scanned.**
- **The original official scan file (`official-starter/synthetic-scan.txt`) was read in read-only mode and was never modified.**

---

## Validation Utility

A small validation script written strictly with the Python 3 standard library (`argparse`, `dataclasses`, `pathlib`, `re`, `sys`) is included at [`validate_scan.py`](validate_scan.py). It parses the `Target:` header and `PORT / STATE / SERVICE` rows from a bounded scan text file and explicitly records any missing or blank service label as `unknown` instead of inferring or inventing a service name.

---

## Summary Table

| Test ID | Category | Input File | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| Test 1 | Ordinary case | [`../official-starter/synthetic-scan.txt`](../official-starter/synthetic-scan.txt) | All 3 reported ports (`22/tcp`, `80/tcp`, `8765/tcp`), states (`closed`, `closed`, `open`), and service labels (`ssh`, `http`, `training-http`) are parsed and interpreted accurately without modification. | Parsed 3 ports: `22/tcp closed ssh` (`OK`), `80/tcp closed http` (`OK`), `8765/tcp open training-http` (`OK`). `Validation result: PASS`. | **PASS** |
| Test 2 | Boundary / failure case | [`dummy-scan-missing-service.txt`](dummy-scan-missing-service.txt) | When a service label is blank/missing on a separate dummy copy, the parser and report treat the service label as `unknown` rather than guessing or inventing a service name. | Parsed 3 ports: `22/tcp closed ssh` (`OK`), `80/tcp closed http` (`OK`), `8765/tcp open unknown` (`MISSING_LABEL -> treated as unknown`). `Validation result: BOUNDARY_HANDLED`. | **PASS** |

---

## Test 1 – Ordinary Case (Official Synthetic Scan)

- **Test input:** [`../official-starter/synthetic-scan.txt`](../official-starter/synthetic-scan.txt) (Target: `loopback-only practice example 127.0.0.1`, containing `22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`).
- **Procedure:**
  1. Read `official-starter/synthetic-scan.txt` directly without editing it.
  2. Run the Python standard-library validation utility:
     ```powershell
     python testing/validate_scan.py official-starter/synthetic-scan.txt
     ```
  3. Cross-check the parsed output line by line against `official-starter/synthetic-scan.txt` and `report/scan-interpretation-report.md`.
- **Expected result:** Every port, state, and illustrative service label from the official loopback-only fixture is transcribed and parsed cleanly (`22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`).
- **Actual result:**
  ```text
  Source: official-starter/synthetic-scan.txt
  Target: loopback-only practice example 127.0.0.1
  Total ports parsed: 3

  PORT       STATE    SERVICE            STATUS
  ----------------------------------------------------------
  22/tcp     closed   ssh                OK
  80/tcp     closed   http               OK
  8765/tcp   open     training-http      OK

  Validation result: PASS (all ports, states, and service labels parsed)
  ```
- **PASS or FAIL:** **PASS**
- **What changed:** Nothing was modified in `official-starter/synthetic-scan.txt`. The validation script read the official fixture and confirmed 1:1 transcription of all 3 ports, states, and service labels.
- **One thing learned:** Even in a simple three-line synthetic scan output, checking exact port numbers, states, and raw service labels prevents accidental assumptions (such as treating `training-http` as an identified software product or version).

---

## Test 2 – Boundary / Failure Case (Missing or Blank Service Label)

- **Test input:** [`dummy-scan-missing-service.txt`](dummy-scan-missing-service.txt), a separate dummy copy of the synthetic fixture where the service label on `8765/tcp open` was intentionally left blank.
- **Procedure:**
  1. Create a separate dummy file `testing/dummy-scan-missing-service.txt` (never touching `official-starter/synthetic-scan.txt`) with `8765/tcp open   ` having no service label.
  2. Run the Python validation utility against the dummy copy:
     ```powershell
     python testing/validate_scan.py testing/dummy-scan-missing-service.txt
     ```
  3. Confirm that the missing service field is flagged and labelled `unknown` instead of defaulting to `http`, `training-http`, or another guessed name.
- **Expected result:** The utility detects the blank service column for `8765/tcp`, marks it as `unknown`, flags `MISSING_LABEL -> treated as unknown`, and does not fabricate a service label.
- **Actual result:**
  ```text
  Source: testing/dummy-scan-missing-service.txt
  Target: loopback-only practice example 127.0.0.1
  Total ports parsed: 3

  PORT       STATE    SERVICE            STATUS
  ----------------------------------------------------------
  22/tcp     closed   ssh                OK
  80/tcp     closed   http               OK
  8765/tcp   open     unknown            MISSING_LABEL -> treated as unknown

  Validation result: BOUNDARY_HANDLED (1 missing service label(s) recorded as 'unknown' without inventing a service name)
  ```
- **PASS or FAIL:** **PASS**
- **What changed:** In the separate dummy copy `testing/dummy-scan-missing-service.txt`, the service label `training-http` on `8765/tcp` was removed (left blank). The parser detected the empty field and output `unknown` with status `MISSING_LABEL -> treated as unknown` rather than inventing a label.
- **One thing learned:** When scan output omits a service label, analysts and tools must explicitly record it as `unknown` rather than guessing from the port number, because non-standard or custom services can run on any port.

---

## Optional / Companion Starter Notes (Separate from Mandatory Checks)

- **Companion script check (`official-starter/hash-demo.py`):** Executed `python official-starter/hash-demo.py` using only the supplied dummy values. Observed output:
  ```text
  Different salts: True
  Different hashes: True
  Correct value: True
  Wrong value: False
  ```
- **Optional local live scan (`official-starter/LOCAL-SCAN-OPTION.md`):** **NOT PERFORMED (optional stretch skipped).** Per `PASS-CHECKLIST.md` and `guide.md`, running a live `nmap` scan against a local training server is optional and not required for completion.

