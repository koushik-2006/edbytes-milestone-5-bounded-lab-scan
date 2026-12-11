# EdBytes Milestone 5 – Bounded Lab Scan Analysis (`edbytes-milestone-5-bounded-lab-scan`)

EdBytes Cybersecurity Internship – Milestone 5: Analysis of a supplied synthetic localhost scan, port-state interpretation, service identification, defensive security recommendations, and testing documentation.

**Direct link to final report:** [`report/scan-interpretation-report.md`](report/scan-interpretation-report.md)

---

## Project Overview

This repository completes **Milestone 5 of 5 ("Read a bounded lab scan")** of the EdBytes Cybersecurity Internship. It documents a careful, evidence-based interpretation of the official EdBytes synthetic loopback scan (`official-starter/synthetic-scan.txt`), explains what reported port states and service labels mean (and do not prove), proposes defensive verification checks, and records standard-library validation tests on both ordinary and boundary cases.

- **Internship:** EdBytes Cybersecurity Internship
- **Milestone:** Milestone 5 of 5 – Read a bounded lab scan (`TASK-CS-04`, starter revision `beginner-20261028`)
- **Official starter pack:** Preserved untouched inside [`official-starter/`](official-starter/)

---

## Objective

Interpret the supplied synthetic localhost scan (`official-starter/synthetic-scan.txt`) accurately using simple, professional cybersecurity terminology and recommend basic defensive security checks without fabricating scan data or claiming unverified vulnerabilities.

---

## Scope and Ethical Considerations

- **Bounded synthetic data only:** All analysis uses the official synthetic loopback fixture (`127.0.0.1`) supplied by EdBytes (`SYNTHETIC teaching fixture; no scan was executed`).
- **No live scanning performed:** No public IP addresses, college networks, third-party hosts, or external devices were scanned. The optional local stretch in `official-starter/LOCAL-SCAN-OPTION.md` was intentionally skipped.
- **Immutability of evidence:** All files inside `official-starter/` are preserved untouched as received from EdBytes.
- **No unsupported vulnerability claims:** This repository never claims that the represented host is vulnerable based solely on an open port or service label.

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

## How to Read the Scan Report

1. Review the primary deliverable at [`report/scan-interpretation-report.md`](report/scan-interpretation-report.md).
2. Compare the port/service table directly against the untouched source fixture [`official-starter/synthetic-scan.txt`](official-starter/synthetic-scan.txt).
3. Review [`testing/TESTING.md`](testing/TESTING.md) to verify the executed ordinary and boundary validation tests and inspect [`testing/validate_scan.py`](testing/validate_scan.py).
4. Cross-check all mandatory items against [`official-starter/PASS-CHECKLIST.md`](official-starter/PASS-CHECKLIST.md).

---

## Key Observations

From [`official-starter/synthetic-scan.txt`](official-starter/synthetic-scan.txt) (target `127.0.0.1`):

| Port | State | Reported Service Label |
|---|---|---|
| `22/tcp` | `closed` | `ssh` |
| `80/tcp` | `closed` | `http` |
| `8765/tcp` | `open` | `training-http` |

- `8765/tcp` is reported as `open` with illustrative label `training-http`, indicating an application listening on loopback port `8765`.
- `22/tcp` (`ssh`) and `80/tcp` (`http`) are reported as `closed`, indicating the host's TCP stack is reachable on those ports with no active listener.
- An open port or service banner/label does **not** prove a vulnerability; further authorised verification of actual software, versions, and configuration is required.

---

## Defensive Recommendations

1. **Verify intended exposure:** Confirm whether `8765/tcp` (`training-http`) is required, ensure it remains bound only to `127.0.0.1` (not `0.0.0.0`), restrict access with host firewall rules, or stop/disable it if unneeded.
2. **Check vendor patch status:** Identify the actual product and exact version from authorised host records (not from the scan label alone), compare against official vendor advisories, and apply supported security updates.
3. **Supporting checks:** Run intentional services with least privilege and secure settings, and periodically verify local listening sockets so unneeded ports (`22/tcp`, `80/tcp`) remain closed.

---

## Testing Summary

Executed using Python 3 standard library (`testing/validate_scan.py`) with full logs in [`testing/TESTING.md`](testing/TESTING.md):

- **Test 1 – Ordinary case (`official-starter/synthetic-scan.txt`):** **PASS.** Accurately parsed all 3 ports (`22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`) without altering the original fixture.
- **Test 2 – Boundary / failure case (`testing/dummy-scan-missing-service.txt`):** **PASS.** On a separate dummy copy with a blank service label on `8765/tcp open`, the script recorded the service as `unknown` (`MISSING_LABEL -> treated as unknown`) rather than inventing a service name.

To re-run the validation checks locally:

```powershell
python testing/validate_scan.py official-starter/synthetic-scan.txt
python testing/validate_scan.py testing/dummy-scan-missing-service.txt
```

---

## Completion Checklist

- [x] Official EdBytes starter pack downloaded and preserved untouched in `official-starter/`.
- [x] Documented loopback-only example (`official-starter/synthetic-scan.txt`) read and verified.
- [x] Complete open and closed port table with exact reported service labels included in `report/scan-interpretation-report.md`.
- [x] Explained open/closed port states and why an open port or banner does not prove a vulnerability.
- [x] Included intended exposure, vendor patch status, and supporting defensive recommendations.
- [x] Documented scan limitations and personal learning reflection.
- [x] Executed and documented ordinary and boundary tests in `testing/TESTING.md`.
- [x] Preserved licensing terms in `LICENSE.txt`.
- [ ] Optional stretch (`official-starter/LOCAL-SCAN-OPTION.md` live loopback scan): *Skipped (optional, not required for completion).*

---

## License

See [`LICENSE.txt`](LICENSE.txt) and [`official-starter/LICENSE.txt`](official-starter/LICENSE.txt). Official EdBytes starter assets are provided under **CC0 1.0**.
