# EdBytes Cybersecurity Internship – Milestone 5: Synthetic Localhost Scan Interpretation Report

**Milestone:** Milestone 5 of 5 – Read a bounded lab scan  
**Prepared by:** koushik-2006  
**Source file:** `official-starter/synthetic-scan.txt` (exact filename: `synthetic-scan.txt`, starter revision `beginner-20261028`)  
**Scope:** Synthetic loopback-only teaching example (`127.0.0.1`)

---

## 1. Project Title and Objective

**Title:** Synthetic Localhost Scan Interpretation and Defensive Security Review  

**Objective:** Read and accurately interpret the official EdBytes synthetic localhost scan output (`synthetic-scan.txt`), explain the meaning and limitations of the reported port states and service labels, and recommend practical defensive verification checks without claiming unverified vulnerabilities or performing unauthorised scanning.

---

## 2. Scope of the Synthetic Localhost Scan

- **Target:** `loopback-only practice example 127.0.0.1`
- **Nature of data:** As stated on line 1 of `synthetic-scan.txt`, this input is a **synthetic teaching fixture** (`SYNTHETIC teaching fixture; no scan was executed`).
- **Boundary and ethics:** Analysis is strictly limited to the official synthetic loopback-only file supplied in `official-starter/`. No live network scans were executed, and no public IP addresses, college networks, third-party hosts, or external devices were targeted.

---

## 3. Exact Source Output and Port/Service Table

Exact source filename: [`../official-starter/synthetic-scan.txt`](../official-starter/synthetic-scan.txt)

For transparency, the complete table below records every port, state, and illustrative service label exactly as reported in `synthetic-scan.txt` (where the column header notes `SERVICE (illustrative label only)`):

| Port | State | Exact Reported Service Label | Interpretation |
|---|---|---|---|
| `22/tcp` | `closed` | `ssh` | Reachable TCP port on `127.0.0.1`, but no SSH daemon or service is currently listening or accepting connections on this port. |
| `80/tcp` | `closed` | `http` | Reachable TCP port on `127.0.0.1`, but no standard HTTP web server is currently listening or accepting connections on this port. |
| `8765/tcp` | `open` | `training-http` | An application or training service is represented as listening and accepting TCP connections on loopback port `8765`, labelled illustratively as `training-http`. |

---

## 4. Explanation of Open and Closed Port States

In TCP port scan reporting, a port state describes how the target host's network stack responds to a connection probe—not whether the host is compromised:

- **Open port (`8765/tcp`):** Indicates that a process is actively listening on TCP port `8765` on the loopback interface (`127.0.0.1`) and accepting incoming TCP connections (completing a TCP three-way handshake in a connect scan). Here, the fixture pairs port `8765/tcp` with the illustrative label `training-http`.
- **Closed port (`22/tcp`, `80/tcp`):** Indicates that probes to those ports are reachable by the host's TCP/IP stack (not silently dropped by a packet filter), but no application is currently bound to or listening on those ports. In a standard TCP connect scan, a closed port typically replies with a TCP Reset (`RST`). Because `22/tcp` and `80/tcp` are closed, the labels `ssh` and `http` simply reflect well-known port mappings rather than active services.

---

## 5. Why an Open Port or Service Banner Does Not Prove a Vulnerability

An open port (`8765/tcp`) or a reported service label/banner (`training-http`) does **not**, by itself, prove that a vulnerability exists or that the target machine is insecure.

- **Labels are not version or patch evidence:** As `synthetic-scan.txt` explicitly notes, *"A service label is an observation, not proof of an exact version or vulnerability."* Port numbers and generic service labels only suggest what protocol might be expected; custom or training applications can listen on any port.
- **Banners can be incomplete, generic, or misleading:** Even when a live service returns a banner, it may omit patch backports, display custom strings, or conceal underlying configuration details.
- **Verification requires authorised context:** Establishing whether an open port introduces risk requires authorised access to host records, configuration files, exact software version information, and official vendor security advisories. Accordingly, this report makes **no claim** that the represented host is vulnerable.

---

## 6. Recommended Defensive Checks

Based strictly on the supplied synthetic loopback scan (`8765/tcp open training-http`, `22/tcp closed ssh`, `80/tcp closed http`), the following basic defensive security checks are recommended:

1. **Verify intended exposure (mandatory check):**
   - Confirm with the system owner or local lab documentation whether a service on `8765/tcp` (`training-http`) is supposed to be running and reachable.
   - Verify that the service is bound only to the loopback interface (`127.0.0.1`) rather than all interfaces (`0.0.0.0`), and use host firewall/access controls to restrict connectivity to authorised local users only. If the training service is no longer needed, stop and disable it.
2. **Check vendor patch status and official security updates (mandatory check):**
   - Determine the actual software product and exact installed version listening on `8765/tcp` from authorised host/package records (never rely solely on a scan label).
   - Compare that version against official vendor security advisories and apply supported security patches or updates.
3. **Review service configuration and least privilege (supporting check):**
   - Confirm that any intentional local HTTP training service runs under a dedicated non-privileged user account rather than root/administrator privileges, and verify that debug modes, verbose error pages, and unnecessary endpoints are disabled.
4. **Confirm closed ports remain unneeded (supporting check):**
   - Periodically verify local listening sockets via authorised host tools to confirm `22/tcp` and `80/tcp` remain closed unless explicitly provisioned and hardened.

---

## 7. Relevant Limitations

- **Synthetic fixture only:** No live scan was executed (`SYNTHETIC teaching fixture; no scan was executed`). Results represent a static training example rather than a live host state.
- **Narrow port and protocol coverage:** Only three TCP ports (`22/tcp`, `80/tcp`, `8765/tcp`) on `127.0.0.1` are represented. Other TCP ports, UDP ports, and non-loopback network interfaces were not tested or included.
- **No version, banner, or configuration visibility:** The output contains no software version numbers, TLS/encryption details, authentication requirements, or host firewall policies. Therefore, the scan alone can neither prove exploitability nor certify that a machine is secure.

---

## 8. Testing Summary

Validation checks were executed using only the supplied official fixture and a separate harmless dummy copy, documented in full in [`../testing/TESTING.md`](../testing/TESTING.md) using [`../testing/validate_scan.py`](../testing/validate_scan.py):

- **Test 1 – Ordinary case (`official-starter/synthetic-scan.txt`):** **PASS.** Parsed all 3 ports (`22/tcp closed ssh`, `80/tcp closed http`, `8765/tcp open training-http`) accurately without altering the original file.
- **Test 2 – Boundary / failure case (`testing/dummy-scan-missing-service.txt`):** **PASS.** On a separate dummy copy where the service label for `8765/tcp open` was intentionally left blank, the validation utility recorded the service as `unknown` (`MISSING_LABEL -> treated as unknown`) rather than guessing or inventing a service name.

**Optional / companion starter items (kept separate from mandatory checks):**
- Executed `official-starter/hash-demo.py` (read-only) with dummy values; observed `Different salts: True`, `Different hashes: True`, `Correct value: True`, `Wrong value: False`.
- The optional local live scan described in `official-starter/LOCAL-SCAN-OPTION.md` was **not performed** (optional stretch skipped, as permitted by `PASS-CHECKLIST.md` and `guide.md`).

---

## 9. Personal Learning Reflection

Working through this bounded lab scan highlighted the clear distinction between network reachability and actual security risk. An `open` port such as `8765/tcp` only tells us that an application is listening on that socket, while `closed` ports (`22/tcp`, `80/tcp`) indicate that no process is currently accepting connections there; neither state on its own reveals software versions, patch levels, or vulnerabilities. I also learned how important it is to treat scan service labels—like `training-http`—strictly as unverified observations and to handle missing labels as `unknown` rather than guessing from port defaults. Ultimately, accurate defensive security work depends on confirming intended exposure and checking vendor patch status through authorised administrative records rather than over-interpreting limited scan output.

---

## 10. Final Requirement Checklist

Cross-checked against [`../official-starter/PASS-CHECKLIST.md`](../official-starter/PASS-CHECKLIST.md) and [`../official-starter/guide.md`](../official-starter/guide.md):

### Mandatory Requirements
- [x] Read the documented loopback-only example (`official-starter/synthetic-scan.txt`).
- [x] Preserved an untouched copy of all official starter files in `official-starter/`.
- [x] Listed every reported open and closed port (`22/tcp`, `80/tcp`, `8765/tcp`) with exact states and reported service labels (`ssh`, `http`, `training-http`).
- [x] Explained in plain language what `open` and `closed` port states mean in this context.
- [x] Clearly explained that an open port or service banner/label does not prove a vulnerability.
- [x] Suggested at least two relevant defensive checks (intended exposure and vendor patch status, plus supporting configuration checks).
- [x] Documented relevant scan and interpretation limitations.
- [x] Completed and documented Test 1 (ordinary case) and Test 2 (boundary/failure case) with actual observed results in `testing/TESTING.md`.
- [x] Included personal learning reflection and ensured no claims of host vulnerability or fabricated evidence.

### Optional Stretch (Not Required for Approval)
- [ ] Optional local live scan (`official-starter/LOCAL-SCAN-OPTION.md`): *Intentionally skipped; optional stretch not required for Milestone 5 completion.*
