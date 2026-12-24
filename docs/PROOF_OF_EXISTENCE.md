# Proof-of-Existence Timestamps for Public-Records Evidence

> **Educational Guide — Not Legal Advice (MIT License):** This guide is for general educational purposes only and is not legal advice. Laws on privacy, public records, and publishing vary by state. You are solely responsible for any files you archive, timestamp, or publish.

---

## 1. Why Timestamp Your Evidence?

Local government websites change all the time. Meeting packets get replaced, old bid tabs disappear, and spreadsheet portals go offline.

A **proof-of-existence timestamp** lets you prove—mathematically and permanently—that a downloaded public record, PDF, or CSV spreadsheet existed in its exact, untouched form on a specific date. Even if an agency later edits or deletes the file from its website, anyone can verify that your copy has not been altered by even a single byte.

---

## 2. Recommended Method: OpenTimestamps (Free, Zero Personal Data On-Chain)

We recommend **[OpenTimestamps](https://opentimestamps.org)** because it is:
- **Completely free** (no crypto wallet, no account, and no cryptocurrency purchase required),
- **Private by design** (your file **never leaves your computer**—only its 64-character SHA-256 digital fingerprint is stamped), and
- **Permanent** (once anchored to the Bitcoin blockchain, anyone can verify it forever without relying on any company or website staying online).

### How It Works in 3 Steps

#### Step A — Create a SHA-256 Fingerprint of Your Evidence File (or ZIP Bundle)
On macOS or Linux (or Git Bash on Windows), run:
```bash
sha256sum evidence_bundle.zip
```
*(On macOS, `shasum -a 256 evidence_bundle.zip` produces the exact same 64-character hash.)*

Think of this 64-character string as a tamper-proof seal. Changing even one comma or digit inside the file produces a completely different hash.

#### Step B — Stamp the Hash With OpenTimestamps
Choose whichever option is easiest for you:

- **Option 1 — Browser Drag-and-Drop (Zero Install):**
  1. Go to **[https://opentimestamps.org](https://opentimestamps.org)**.
  2. Drag and drop your file onto the **Stamp** box. Your browser computes the SHA-256 hash locally on your device—**the file itself is never uploaded**.
  3. Save the tiny `.ots` receipt file (for example, `evidence_bundle.zip.ots`) right next to your original file.

- **Option 2 — Command Line (`ots` CLI):**
  ```bash
  pip install opentimestamps-client
  ots stamp evidence_bundle.zip
  ```
  Wait a few hours for the next Bitcoin block confirmation, then upgrade your receipt so it is completely self-contained:
  ```bash
  ots upgrade evidence_bundle.zip.ots
  ```

#### Step C — Verify Anytime in the Future
To prove your file existed untouched on that date, keep the original file and its `.ots` receipt together. Anyone can verify them either by dropping both files onto `https://opentimestamps.org` or running:
```bash
ots verify evidence_bundle.zip.ots
```
Because **zero personal information and zero document text** ever touch the blockchain, OpenTimestamps carries none of the legal or privacy risks of publishing files to permanent public storage.

---

## 3. Optional Self-Directed Decentralized Storage (IPFS / Arweave) — Mandatory Legal Warning

Some researchers ask whether they should upload entire public-record files to permanent decentralized networks like **IPFS** or **Arweave** so the documents can never be taken down.

**Read this warning carefully before using any permanent storage network:**

Files pinned to IPFS or stored permanently on Arweave are **immutable**. Once published there, **you cannot delete, edit, or retract them**, and you **cannot honor a legal takedown notice**. That creates real legal risks:

- **Strict-Liability Address Takedown Laws (such as New Jersey's Daniel's Law):** Certain states require websites and publishers to remove protected public officials' home addresses or unlisted phone numbers within strict deadlines (e.g., **10 business days** under New Jersey's Daniel's Law), with statutory damages if you fail to comply. You cannot comply with a takedown order if the file is permanently pinned on an immutable network.
- **State Anti-Doxxing Laws:** Publishing private home addresses, personal phone numbers, or family details can trigger civil or criminal anti-doxxing liability.
- **Defamation & Retraction Statutes:** Many states give publishers a window to retract or correct an error to limit damages. Permanent storage removes your ability to edit or retract a mistake.
- **Restricted Federal & State Records:** Federal laws restrict disclosing certain records even if they accidentally appear in a public-records release, including **DPPA** (driver's license / motor-vehicle records), **HIPAA** (protected health information), **FERPA** (student education records), and **IRS** tax-return information.

### Hard Rules If You Ever Consider Permanent Storage
1. **Never** upload personal home addresses, personal phone numbers, personal emails, Social Security numbers, unverified allegations, or restricted records (DPPA/HIPAA/FERPA/IRS) to IPFS, Arweave, or any immutable network.
2. **Use OpenTimestamps first:** In almost every citizen audit, keeping the actual files in your own private/controlled archive and stamping only their **SHA-256 hash** with OpenTimestamps gives you full proof of existence with zero takedown risk.
3. **Self-Directed Responsibility Only:** If you still choose to self-pin pure, verified public government records (such as official board minutes or redacted public budgets) to IPFS or Arweave, you do so directly on your own responsibility. **TaxDollarWatch does not host, pin, or curate third-party uploads.**

---

> **License & Disclaimer:** Released under the [MIT License](../LICENSE) for educational use only. Nothing in this document is legal advice. Consult a qualified attorney in your state if you have legal questions about publishing or archiving public records.
