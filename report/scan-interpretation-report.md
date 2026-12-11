# EdBytes Cybersecurity Internship – Milestone 5: Synthetic Localhost Scan Interpretation Report

**Milestone:** Milestone 5 of 5 – Read a bounded lab scan (`TASK-CS-04`)  
**Prepared by:** koushik-2006  
**Source file:** `official-starter/synthetic-scan.txt` (exact filename: `synthetic-scan.txt`, starter revision `beginner-20261028`)  
**Scope:** Synthetic loopback-only teaching example (`127.0.0.1`)

---

## 1. Project Introduction

This report documents the analysis of the official EdBytes synthetic localhost scan supplied for **EdBytes Cybersecurity Internship – Milestone 5 of 5**. Rather than performing live network reconnaissance, the exercise focuses on accurately reading a bounded loopback scan fixture, distinguishing port states from confirmed security findings, and identifying practical defensive verification steps.

---

## 2. Milestone Objective

Read and interpret the supplied synthetic localhost scan (`official-starter/synthetic-scan.txt`), record every reported open and closed port alongside its exact illustrative service label, explain why an open port or service banner does not establish a vulnerability, and recommend basic defensive security checks backed by verified ordinary and boundary test cases.

---

## 3. Scope and Loopback-Only Explanation

- **Target:** `loopback-only practice example 127.0.0.1`
- **Synthetic fixture notice:** Line 1 of `synthetic-scan.txt` explicitly states: `SYNTHETIC teaching fixture; no scan was executed.`
- **Loopback-only boundary:** `127.0.0.1` is the IPv4 loopback address, which refers strictly to the local host itself and is never routable across external networks.
- **Ethical boundaries observed:** No live network scanning was executed. No public IP addresses, college networks, third-party systems, or other people's devices were scanned, and all files in `official-starter/` remain untouched.

---

## 4. Source Scan File Identification

- **Exact source filename:** `synthetic-scan.txt`
- **Repository path:** [`../official-starter/synthetic-scan.txt`](../official-starter/synthetic-scan.txt)
- **Starter pack revision:** `beginner-20261028` (per `official-starter/START-HERE.md`)
- **Verbatim source lines:**
  - `SYNTHETIC teaching fixture; no scan was executed.`
  - `Target: loopback-only practice example 127.0.0.1`
  - `PORT     STATE  SERVICE (illustrative label only)`
  - `22/tcp   closed ssh`
  - `80/tcp   closed http`
  - `8765/tcp open   training-http`
  - `A service label is an observation, not proof of an exact version or vulnerability.`

---

## 5. Actual Open Ports

Only **one** port is reported as `open` in `official-starter/synthetic-scan.txt`:

- **`8765/tcp`** — State: **`open`**, Reported service label: **`training-http`**

---

## 6. Actual Closed Ports

**Two** ports are reported as `closed` in `official-starter/synthetic-scan.txt`:

- **`22/tcp`** — State: **`closed`**, Reported service label: **`ssh`**
- **`80/tcp`** — State: **`closed`**, Reported service label: **`http`**

---

## 7. Exact Reported Service Labels

The table below preserves every port, state, and service label exactly as written in `official-starter/synthetic-scan.txt` (where the column header specifies `SERVICE (illustrative label only)`):

| Port | State | Exact Reported Service Label | Notes from Source |
|---|---|---|---|
| `22/tcp` | `closed` | `ssh` | Illustrative port-based label; no service is listening. |
| `80/tcp` | `closed` | `http` | Illustrative port-based label; no service is listening. |
| `8765/tcp` | `open` | `training-http` | Illustrative label; not proof of exact software, version, or vulnerability. |

---

## 8. Explanation of the Scan Observations

- **What `open` means (`8765/tcp`):** In TCP scanning terminology, an `open` port means a process is bound to that socket (`127.0.0.1:8765`) and actively accepting TCP connection requests (completing the TCP three-way handshake in a connect scan).
- **What `closed` means (`22/tcp`, `80/tcp`):** A `closed` port means the host's network stack is reachable on that port (the probe is not silently dropped by a firewall), and the host responds—typically with a TCP Reset (`RST`)—indicating that no application is currently listening on that port. Because `22/tcp` and `80/tcp` are closed, `ssh` and `http` simply reflect standard port-number labels rather than active services.

---

## 9. Why an Open Port or Service Banner Does Not Establish a Vulnerability

An open port (`8765/tcp`) or a reported service label/banner (`training-http`) does **not**, by itself, prove that a vulnerability exists or that the represented host is insecure:

1. **Illustrative labels are not software inventories:** As `synthetic-scan.txt` warns, *"A service label is an observation, not proof of an exact version or vulnerability."* Scan labels often map from default port tables or generic identifiers rather than confirmed package names.
2. **Banners can be generic, incomplete, or inaccurate:** Even in live environments, service banners may be customized, truncated, or omit security patches backported by an operating system maintainer.
3. **Authorised context is required:** Confirming whether an open port poses a risk requires authorised verification of the actual running binary, exact version, configuration, access controls, and official vendor security advisories. This report makes **no claim** that the supplied host is vulnerable.

---

## 10. Practical Defensive Checks (Overview)

Based strictly on the supplied loopback scan observations (`8765/tcp open training-http`, `22/tcp closed ssh`, `80/tcp closed http`), defensive verification should focus on two primary checks—**intended service exposure** and **vendor patch status**—supported by basic configuration hygiene:

- Confirm whether `8765/tcp` (`training-http`) is intentionally active and restricted to authorized local access.
- Verify the actual software version and patch status via authorised host records.
- Confirm that any intentional local training service runs with least privilege and secure settings, and periodically audit local listening sockets so `22/tcp` and `80/tcp` remain closed unless explicitly needed.

---

## 11. Intended Service Exposure Verification

1. **Confirm business/lab necessity:** Check local documentation or consult the system owner to verify whether the `training-http` service on `8765/tcp` is intentionally running.
2. **Verify interface binding:** Confirm on the host that the service binds strictly to `127.0.0.1` (loopback only) rather than `0.0.0.0` (all interfaces), preventing accidental exposure on LAN or external networks.
3. **Apply host firewall / access controls:** Restrict local access to authorised users, and stop or disable the service immediately if the training session is complete.

---

## 12. Vendor Patch Status Verification

1. **Identify exact software from authorised host records:** Do not rely on the scan label `training-http`. Check the host's package manager, application manifest, or service configuration to identify the exact software product and version listening on `8765/tcp`.
2. **Cross-check vendor advisories:** Compare the verified product and version against official vendor security advisories and CVE/release notes.
3. **Apply supported updates:** Install supported security patches or upgrade to a maintained release if the version is outdated, then verify service functionality and least-privilege execution (non-admin service account, no debug mode or default test secrets).

---

## 13. Security Limitations

- **Synthetic teaching fixture:** No actual scan was executed (`SYNTHETIC teaching fixture; no scan was executed`).
- **Limited scope:** Only three TCP ports (`22/tcp`, `80/tcp`, `8765/tcp`) on loopback `127.0.0.1` are included; UDP ports, the remaining 65,532 TCP ports, and non-loopback interfaces are not represented.
- **No host-side or version telemetry:** The fixture provides no software versions, TLS details, authentication policies, or firewall rule sets. Therefore, scan output alone cannot prove exploitability or confirm that a host is secure.

---

## 14. Testing Results

Both mandatory test scenarios were executed using the Python 3 standard-library validation utility ([`../testing/validate_scan.py`](../testing/validate_scan.py)) and documented in full in [`../testing/TESTING.md`](../testing/TESTING.md):

- **Test Case 1 – Ordinary Case (`official-starter/synthetic-scan.txt`):** **PASS.** Parsed all 3 ports (`22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`) accurately without modifying the official fixture (`Validation result: PASS`).
- **Test Case 2 – Boundary / Failure Case (`testing/dummy-scan-missing-service.txt`):** **PASS.** On a separate dummy copy where the service label for `8765/tcp open` was intentionally left blank, the validator safely recorded the missing label as `unknown` (`MISSING_LABEL -> treated as unknown`) without inventing a service name (`Validation result: BOUNDARY_HANDLED`).

*Optional / companion items kept separate:* `official-starter/hash-demo.py` was executed read-only with dummy values (`Different salts: True`, `Different hashes: True`, `Correct value: True`, `Wrong value: False`). The optional live local scan (`official-starter/LOCAL-SCAN-OPTION.md`) was skipped as permitted.

---

## 15. What I Changed

- **Preserved untouched official data:** Kept all 11 official files inside `official-starter/` completely unmodified.
- **Created separate dummy test input:** Created `testing/dummy-scan-missing-service.txt` as a copy of `synthetic-scan.txt` with one intentional change—removing `training-http` from `8765/tcp open` so the service label is blank—to verify safe boundary handling (`unknown`).
- **Added validation and documentation files:** Created `testing/validate_scan.py` (standard-library parser/validator), `testing/TESTING.md`, `report/scan-interpretation-report.md`, `README.md`, `LICENSE.txt`, and `.gitignore`, and removed empty scaffold placeholders.

---

## 16. What I Learned

I learned that port scan results separate network reachability from confirmed security risk: an `open` port (`8765/tcp`) shows only that an application is listening, while `closed` ports (`22/tcp`, `80/tcp`) show no active listener, and neither proves a vulnerability or exact software version. Equally important, when a scan label is missing or blank, analysts and validation scripts must mark it as `unknown` rather than guessing from port numbers, and always verify intended exposure and vendor patch status through authorised host records.

---

## 17. Final Conclusion

The official EdBytes synthetic localhost scan (`official-starter/synthetic-scan.txt`) shows `8765/tcp` as `open` (`training-http`) and `22/tcp` (`ssh`) and `80/tcp` (`http`) as `closed` on loopback `127.0.0.1`. Because scan labels and port states alone do not establish vulnerabilities, defensive follow-up should confirm that `8765/tcp` is intentionally exposed only on loopback and verify the underlying software's vendor patch status via authorised host records. All mandatory EdBytes Milestone 5 interpretation, testing, and documentation requirements have been verified and completed.

---

## 18. Requirement Completion Checklist

- [x] Read the documented loopback-only example (`official-starter/synthetic-scan.txt`).
- [x] List all actual open and closed ports (`8765/tcp` open; `22/tcp`, `80/tcp` closed).
- [x] Include the exact reported service labels (`ssh`, `http`, `training-http`).
- [x] Explain that an open port or banner does not prove a vulnerability.
- [x] Suggest at least two defensive checks (intended exposure and vendor patch status).
- [x] Complete an ordinary test (`testing/TESTING.md` – Test 1).
- [x] Complete a relevant boundary or failure test using dummy data (`testing/TESTING.md` – Test 2).
- [x] Explain what was changed (Section 15 and `testing/TESTING.md`).
- [x] Explain one thing learned (Section 16 and `testing/TESTING.md`).
- [x] Provide one complete scan-interpretation report (`report/scan-interpretation-report.md`).
- [x] Verify the report is readable and contains no unfinished placeholders.
- [x] Verify all repository documentation links.
- [x] Preserve the official starter files (`official-starter/`).
