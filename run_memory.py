"""Explicit vault launcher for the unchanged Memory MCP RC1 modules."""
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Strata Memory MCP v0.3.0-rc1 (STDIO)")
    parser.add_argument("--vault", required=True, type=Path,
                        help="Absolute path to an existing Markdown vault with 90-Inbox")
    args = parser.parse_args()
    root = args.vault.expanduser()
    if not root.is_absolute() or ".." in root.parts:
        parser.error("--vault must be an absolute path without '..' components")
    import memory_mcp as base
    import memory_mcp_v030_rc1 as rc
    # Do not resolve(): link/reparse-point checks must inspect the supplied path.
    base.ROOT = root
    try:
        base.check_root()
        base.safe_stat(root / base.INBOX, directory=True)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Vault validation failed: {exc}\n")
    rc.MCP.run(transport="stdio")

if __name__ == "__main__":
    main()
