#!/usr/bin/env python3
"""15-Minute Safety Check: look for problems in files before you publish them.

Runs on your computer, sends nothing anywhere and changes no files.
Copyright 2026 Kayle McCarthy. Licensed under the Apache License 2.0. See LICENSE.
"""
import argparse, datetime, fnmatch, io, json, os, re, subprocess, sys, zipfile

VERSION = "0.1.0"
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}
IGNORE_FILE, IGNORE_MARK = ".safety-check-ignore", "safety-check: ignore"
MAX_BYTES, MAX_UNZIPPED = 20_000_000, 100_000_000
INFRA = (".tf", ".tfvars", ".hcl", ".json", ".yml", ".yaml", ".template")
I = re.IGNORECASE

# id, level, what it means, what to do, pattern, file endings it applies to (None = every file)
RULES = [
    ("private-key", "HIGH", "A private key", "Remove it, make a new key pair and stop using this one.", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----"), None),
    ("aws-key", "HIGH", "An AWS access key ID", "Deactivate it in IAM, then make a new one or use a role.", re.compile(r"\b(?:AKIA|ASIA)[A-Z2-7]{16}\b"), None),
    ("github-token", "HIGH", "A GitHub token", "Revoke it in GitHub settings.", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{60,})"), None),
    ("google-key", "HIGH", "A Google API key or OAuth secret", "Delete or restrict it in Google Cloud.", re.compile(r"\bAIza[A-Za-z0-9_-]{35}|\bGOCSPX-[A-Za-z0-9_-]{28}"), None),
    ("slack-token", "HIGH", "A Slack token", "Revoke it in Slack.", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{20,}"), None),
    ("stripe-key", "HIGH", "A live Stripe key", "Roll it in the Stripe dashboard.", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{20,}"), None),
    ("password", "HIGH", "A password or secret written in the file", "Move it to an environment variable or secret store, then change it.",
     re.compile(r"(?:password|passwd|secret|api_?key|access_?token|client_?secret)[\"']?\s*(?:=|:)\s*[\"']([^\"'\s]{8,})[\"']", I), None),
    ("url-password", "HIGH", "A password inside a web address", "Remove it and change the password.", re.compile(r"\b[a-z][a-z0-9+.-]{0,20}://[^\s/:@\"']{1,200}:([^\s/@\"']{6,200})@", I), None),
    ("open-network", "HIGH", "A rule that lets the whole internet in", "Allow only the addresses that need access, above all for SSH (22) and RDP (3389).",
     re.compile(r"(?:cidr\w*|source_ranges|CidrIp(?:v6)?)[\"']?\s*[=:]\s*\[?\s*[\"']?(?:0\.0\.0\.0/0|::/0)", I), INFRA),
    ("iam-admin", "HIGH", "An IAM policy that allows every action", "List only the actions and resources that are needed.", re.compile(r"\bactions?[\"']?\s*[=:]\s*\[?\s*[\"'](?:\*|\*:\*)[\"']", I), INFRA),
    ("public-bucket", "HIGH", "Storage that anyone can read", "Make it private unless it is a public website.", re.compile(r"\bacl[\"']?\s*[=:]\s*[\"']?public-read", I), INFRA),
    ("ssh-root", "MEDIUM", "SSH lets root sign in", "Set PermitRootLogin no.", re.compile(r"^\s*PermitRootLogin\s+yes", I), None),
    ("ssh-password", "MEDIUM", "SSH accepts passwords", "Use keys and set PasswordAuthentication no.", re.compile(r"^\s*PasswordAuthentication\s+yes", I), None),
    ("ssh-host-check", "MEDIUM", "SSH does not check who it is talking to", "Remove this setting and save the server's host key.", re.compile(r"StrictHostKeyChecking[\s=]+no\b", I), None),
    ("tls-off", "MEDIUM", "TLS certificate checks are switched off", "Remove this so that connections are checked.",
     re.compile(r"\bverify\s*=\s*False\b|rejectUnauthorized\s*:\s*false|InsecureSkipVerify\s*:\s*true|\bcurl\s+(?:-\w+\s+)*(?:-k|--insecure)\b|_create_unverified_context|sslVerify\s*=?\s*false"), None),   # safety-check: ignore
    ("tls-old", "MEDIUM", "An old, unsafe TLS or SSL version", "Allow TLS 1.2 and newer only.", re.compile(r"\b(?:PROTOCOL_(?:SSLv3|TLSv1(?:_1)?)|ssl_protocols\b.*\b(?:SSLv3|TLSv1(?:\.1)?)(?=[\s;]))"), None),
    ("copyleft", "LEGAL", "Text from a GPL-family licence", "Check that your project follows that licence, or remove the code.", re.compile(r"under the terms of the GNU (?:Affero |Lesser |Library )?General Public License", I), None),
    ("private-notice", "LEGAL", "A notice that this may be private or company work", "Publish it only with the owner's written permission.",
     re.compile(r"\b(?:proprietary and confidential|company confidential|confidential and proprietary|do not distribute|internal use only)\b", I), None),   # safety-check: ignore
    ("other-owner", "LEGAL", "A copyright notice", "If it is not yours, check the licence allows this and keep the notice.", re.compile(r"(?:copyright|©)\s*(?:\(c\)|©)?\s*(?:\d{4}[\d\s,–-]*)\s*(?:by\s+)?([A-Z][^\n<>\"]{2,60})", I), None),
    ("email", "PRIVACY", "An email address", "Remove it unless its owner agreed to have it published.", re.compile(r"\b[A-Za-z0-9._%+-]{1,64}@((?:[A-Za-z0-9-]{1,63}\.){1,8}[A-Za-z]{2,24})\b"), None),
    ("sa-id", "PRIVACY", "A number that looks like a South African ID number", "Remove it.", re.compile(r"(?<![\d.])\d{13}(?![\d.])"), None),
    ("card", "PRIVACY", "A number that looks like a bank card", "Remove it.", re.compile(r"(?<![\d.-])(?:4\d{3}|5[1-5]\d\d|3[47]\d\d|6011)[ -]?\d{4}[ -]?\d{4}[ -]?\d{3,4}(?![\d.-])"), None),
]
LEVELS = ["HIGH", "PRIVACY", "MEDIUM", "LEGAL"]
RISKY_NAMES = {".env": "settings file that often holds passwords", "id_rsa": "SSH private key", "id_ed25519": "SSH private key", "id_ecdsa": "SSH private key",
               "*.pem": "certificate or key file", "*.p12": "certificate with its key", "*.pfx": "certificate with its key", "*.jks": "key store", "*.keystore": "key store",
               "credentials.json": "credentials file", "*.tfstate": "Terraform state, which can hold secrets", "*.kdbx": "password database"}
PLACEHOLDER = re.compile(r"example|changeme|placeholder|your[_-]|xxxx|\*\*\*|<.*>|\$\{|\$\(|\{\{|os\.environ|process\.env|dummy|redacted", I)
SAFE_MAIL = re.compile(r"(?:^|\.)(?:example\.(?:com|org|net)|noreply\.github\.com|test|invalid|localhost|example)$|\.(?:png|jpe?g|gif|svg|webp)$", I)

def luhn(number):
    digits = [int(c) for c in number if c.isdigit()][::-1]
    return sum(d if i % 2 == 0 else sum(divmod(d * 2, 10)) for i, d in enumerate(digits)) % 10 == 0

def real(rule, match, owner):
    """Filters out matches that are clearly harmless."""
    text = match.group(0)
    if rule in ("password", "url-password"): return not PLACEHOLDER.search(match.group(1))
    if rule == "aws-key": return not text.endswith("EXAMPLE")
    if rule == "email": return not SAFE_MAIL.search(match.group(1)) and not text.startswith(("git@", "noreply@"))
    if rule == "card": return luhn(text)
    if rule == "other-owner": return not (owner and all(word in match.group(1).lower() for word in owner.lower().split()))
    if rule == "sa-id":
        if text[10] not in "012" or not luhn(text): return False
        for century in ("19", "20"):
            try: datetime.date(int(century + text[:2]), int(text[2:4]), int(text[4:6])); return True
            except ValueError: pass
        return False
    return True

def pieces(line, size=20000, overlap=300):
    """Cuts very long lines, such as minified code, so that checking them stays fast."""
    return [line[i:i + size] for i in range(0, max(len(line) - overlap, 1), size - overlap)]

def scan_text(text, name, owner=""):
    """Yields (level, id, place, meaning, fix). The matched secret itself is never included."""
    ending = os.path.splitext(name.split("!")[-1])[1].lower()
    for number, line in enumerate(text.splitlines(), 1):
        if IGNORE_MARK in line: continue
        parts = pieces(line)
        for id, level, meaning, fix, pattern, endings in RULES:
            if endings and ending not in endings: continue
            if any(real(id, m, owner) for part in parts for m in pattern.finditer(part)): yield level, id, f"{name}:{number}", meaning, fix

def scan_bytes(data, name, owner="", depth=0):
    base = os.path.basename(name.split("!")[-1])
    for pattern, what in RISKY_NAMES.items():
        if fnmatch.fnmatch(base, pattern): yield "HIGH", "risky-file", name, f"This is a {what}", "Do not publish it. Add it to .gitignore."
    if data[:4] == b"PK\x03\x04" and depth < 3:   # zip, docx, xlsx, pptx, jar, apk
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                total = 0
                for info in z.infolist():
                    total += info.file_size
                    if total > MAX_UNZIPPED: yield "MEDIUM", "not-checked", name, "The rest of this archive is too big to check", "Check it by hand."; break
                    if not info.is_dir(): yield from scan_bytes(z.read(info), f"{name}!{info.filename}", owner, depth + 1)
        except (zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError, OSError, ValueError):
            yield "MEDIUM", "not-checked", name, "This archive is locked or damaged", "Open it and check it by hand."
        return
    wide = data[:2] in (b"\xff\xfe", b"\xfe\xff")   # UTF-16, which some Windows programs save
    binary = b"\0" in data[:4096] and not wide
    if binary:   # keep readable pieces; only key patterns are reliable in them
        text = "\n".join(p.decode("ascii") for p in re.findall(rb"[\x20-\x7e]{16,}", data))
        for found in scan_text(text, name, owner):
            if found[1] in ("private-key", "aws-key", "github-token", "google-key", "slack-token", "stripe-key"): yield found[0], found[1], name, found[3], found[4]
        return
    text = data.decode("utf-16" if wide else "utf-8", errors="replace")
    if name.lower().endswith((".xml", ".rels")) and "!" in name: text = re.sub(r"</w:p>|</a:p>|</si>", "\n", text); text = re.sub(r"<[^>]+>", "", text)
    yield from scan_text(text, name, owner)

def files_in(folder):
    """What Git would publish, or every file when this is not a Git folder."""
    try:
        out = subprocess.run(["git", "-C", folder, "ls-files", "-z", "--cached", "--others", "--exclude-standard"], capture_output=True, check=True).stdout
        return sorted({n for n in map(os.fsdecode, out.split(b"\0")) if n and not SKIP_DIRS & set(n.split("/")[:-1])})
    except (OSError, subprocess.CalledProcessError):
        found = []
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            found += [os.path.relpath(os.path.join(root, n), folder) for n in names]
        return sorted(found)

def scan_folder(folder, owner=""):
    ignore = []
    path = os.path.join(folder, IGNORE_FILE)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f: ignore = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    names, results = files_in(folder), []
    for name in names:
        full, shown = os.path.join(folder, name), name.replace(os.sep, "/")
        if any(fnmatch.fnmatch(shown, g) for g in ignore) or os.path.islink(full) or not os.path.isfile(full): continue
        if os.path.getsize(full) > MAX_BYTES: results.append(("MEDIUM", "not-checked", shown, "This file is over 20 MB, so it was not checked", "Check it by hand.")); continue
        with open(full, "rb") as f: results += scan_bytes(f.read(), shown, owner)
    top = {n.replace(os.sep, "/").lower().split(".")[0] for n in names if "/" not in n.replace(os.sep, "/")}
    if not top & {"license", "licence", "copying"}: results.append(("LEGAL", "no-licence", folder, "There is no LICENSE file, so others may not legally reuse this", "Choose a licence, for example at choosealicense.com."))
    return results

def scan_history(folder):
    """Keys that were deleted later are still in Git history, so look there too."""
    process = subprocess.Popen(["git", "-C", folder, "log", "--all", "-p", "--no-color", "--no-ext-diff", "--unified=0", "--format=commit %h"], stdout=subprocess.PIPE)
    commit, name, seen = "", "", set()
    for raw in process.stdout:
        line = raw.decode("utf-8", errors="replace").rstrip("\n")
        if line.startswith("commit "): commit = line[7:]
        elif line.startswith("+++ "): name = line[6:]
        elif line.startswith("+"):
            for level, id, _, meaning, fix in scan_text(line[1:], name):
                if level == "HIGH" and (id, name) not in seen: seen.add((id, name)); yield level, id, f"{name} in commit {commit}", meaning + " in Git history", fix
    process.stdout.close()
    if process.wait(): sys.exit("Git could not read the history.")

def main(argv=None):
    a = argparse.ArgumentParser(description="Check files for secrets, personal data, unsafe settings and licence problems before you publish them.")
    a.add_argument("folder", nargs="?", default=".")
    a.add_argument("--owner", default="", help="your name, so that your own copyright notices are not listed")
    a.add_argument("--history", action="store_true", help="also look for secrets in old Git commits")
    a.add_argument("--strict", action="store_true", help="fail on every finding, not only HIGH and PRIVACY")
    a.add_argument("--json", action="store_true", help="print the results as JSON")
    a.add_argument("--version", action="version", version=VERSION)
    o = a.parse_args(argv)
    if not os.path.isdir(o.folder): a.error(f"there is no folder called {o.folder}")
    results = scan_folder(o.folder, o.owner) + (list(scan_history(o.folder)) if o.history else [])
    results = sorted(set(results), key=lambda r: (LEVELS.index(r[0]), r[2], r[1]))
    if o.json: print(json.dumps([dict(zip(("level", "id", "place", "meaning", "fix"), r)) for r in results], indent=1))
    else:
        for level, id, place, meaning, fix in results:
            place = re.sub(r"[\x00-\x1f\x7f-\x9f]", "?", place)   # a file name must not be able to control the terminal
            print(f"{level:8}{place}\n        {meaning} [{id}]. {fix}")
        print(f"\n{len(results)} to look at." if results else "Nothing found. That is a good sign, not a guarantee.")
    return int(any(o.strict or r[0] in ("HIGH", "PRIVACY") for r in results))

if __name__ == "__main__": sys.exit(main())
