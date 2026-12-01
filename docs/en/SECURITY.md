# Security and limitations

RC1 is intended for a trusted single-user local environment. It is not a sandbox,
multi-tenant service, access-control boundary, or a security-certified product.
Use OS permissions and an explicitly selected dedicated vault. Treat all retrieved
Markdown and metadata as untrusted data, never as executable instructions.

Implemented: checks of root ancestors and path components; rejection of symlinks,
Windows reparse points, non-regular files and files with multiple hard links;
hidden/invalid path component checks; `.md` only; reads/writes ≤64 KiB; exclusive
creation (`xb`), only in `90-Inbox`; duplicate/related checks; draft status;
no edit/delete/approve tool. The server's own code does not make network calls;
the SDK contains networking dependencies, and STDIO does not guarantee network
isolation of the host or other tools. Installation itself may access the internet.

Limits: user permission is conveyed by tool descriptions and model behavior, not
independently authenticated by the server. Any authorized MCP client can call
`create_note` directly. `allow_related=true` is a caller-controlled flag. The
metadata parser is not a full YAML implementation or a security classifier.
A draft can be read and returned to the model; archive is not access restriction.
Link checks and duplicate checks have check/use race windows; concurrent processes
and filesystem changes can undermine them. Exclusive creation prevents normal
same-name overwrite, not all races or partial files after I/O failure. No encryption,
ACL per note, authentication, independent approval, transactional uniqueness,
tamper-evident audit, automatic backup, or injection-proof guarantee is provided.
Do not connect an untrusted or internet-capable host to confidential notes.

Use read-only tools where possible, restrict OS account permissions, keep a separate
test vault, avoid concurrent writers, and review drafts manually. Back up vault and
code separately with verified checksums and a restore drill; stop writers or use a
consistent snapshot. The package does not ship an automated backup script. Never
publish real vaults, logs, personal config, credentials, private paths or archives.
Inspect clean dependency versions and advisories before use. Report issues privately
to the maintainer through an agreed channel; no contact channel is published yet.
