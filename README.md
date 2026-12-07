# EncryptedDatabase

**Project Type:** Type A (ID: 13) — 30 Points  
**Author:** George-Gabriel Botezatu  
**Stack:** Python 3, SQLite, `cryptography`, `pytest`  

A CLI-based encrypted file storage system that uses SQLite for metadata management and asymmetric encryption (RSA) to securely store, retrieve, and delete files on disk.

---

## Academic Calendar & Deadlines

* **Week 11:** Dec 07 – Dec 13, 2026
* **Week 12:** Dec 14 – Dec 20, 2026
* **Winter Break:** Dec 21, 2026 – Jan 03, 2027
* **Week 13 (Target — 30 pts):** Jan 04 – Jan 10, 2027 *(Must present by end of Week 13 for full 30 points)*
* **Week 14 (Final Buffer — 25 pts):** Jan 11 – Jan 17, 2027 *(Re-presentation / final deadline for 25 points)*

> **Important Rules:**
> * No partial grading (Type A receives 30, 25, or 0 points).
> * Each phase must be committed separately on GitHub with a clear name and functional code.
> * Full compliance with **PEP 8** (code style) and **PEP 257** (docstrings for every module, class, method, and function) is mandatory.
> * Announce the Teaching Assistant **1–2 days before** the presentation.

---

## Implementation Phases & Schedule

| Phase | Title | Target Deadline | Status |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Database and storage layout design | Dec 10, 2026 (Week 11) | [ ] |
| **Phase 2** | Asymmetric key generation and management | Dec 13, 2026 (Week 11) | [ ] |
| **Phase 3** | File encryption and addition to database | Dec 17, 2026 (Week 12) | [ ] |
| **Phase 4** | File retrieval and decryption | Dec 20, 2026 (Week 12) | [ ] |
| **Phase 5** | File deletion and metadata cleanup | Jan 05, 2027 (Week 13) | [ ] |
| **Phase 6** | Testing, error handling, and CLI interface | Jan 07, 2027 (Week 13) | [ ] |
| **Presentation** | Announce TA (Jan 06–07) & Present for 30 pts | Jan 08 – Jan 10, 2027 (Week 13) | [ ] |

---

## Detailed Phase Breakdown

### Phase 1: Database and storage layout design
* Define file path structure for encrypted files (`storage/`).
* Define SQLite metadata schema (`filename`, `encrypted_path`, `encryption_method`, `key_id`, `created_at`, etc.).
* Validate database connectivity.
* **Functional Output:** Database schema created and file storage path structured, ready for file insertion.

### Phase 2: Asymmetric key generation and management
* Generate public/private key pairs.
* Store private keys securely (`keys/`).
* Map keys to file metadata in the database.
* **Functional Output:** Key pairs generated and associated with file entries in a secure and testable way.

### Phase 3: File encryption and addition to database
* Read user-selected file content.
* Encrypt content using asymmetric encryption with the public key.
* Store encrypted file on disk and register metadata in SQLite.
* **Functional Output:** Files are encrypted, saved on disk, and registered in the database with correct metadata.

### Phase 4: File retrieval and decryption
* Fetch encrypted file path and metadata from the database.
* Decrypt content using the associated private key.
* Output original file content to the user.
* **Functional Output:** User can retrieve and decrypt any stored file successfully.

### Phase 5: File deletion and metadata cleanup
* Delete encrypted file from disk.
* Remove corresponding entry from the database.
* Ensure no residual data or orphaned keys remain.
* **Functional Output:** Files and metadata are securely deleted with integrity checks.

### Phase 6: Testing, error handling, and CLI interface
* Handle missing files, corrupted metadata, and key issues gracefully.
* Implement clear CLI commands (`add`, `read`, `delete`, `list`).
* Add logging and automated unit tests (`pytest`).
* Format and verify PEP 8 & PEP 257 compliance (`black`, `flake8`).
* **Functional Output:** Stable, test-validated CLI tool with encrypted file management and reliable error handling.

---

## Project Structure

```text
encrypted-database-python/
├── keys/                # Securely stored asymmetric key pairs (ignored by Git)
├── storage/             # Encrypted files on disk (ignored by Git)
├── src/
│   ├── __init__.py
│   ├── database.py      # SQLite schema, connection, and CRUD operations
│   ├── crypto.py        # Key generation, encryption, and decryption logic
│   └── cli.py           # Command-line interface and logging
├── tests/               # Automated unit tests (pytest)
├── requirements.txt
├── .gitignore
└── README.md