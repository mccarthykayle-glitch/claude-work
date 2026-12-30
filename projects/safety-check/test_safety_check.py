"""Fake secrets here are put together from pieces, so no real-looking key is stored in this file."""
import contextlib, io, os, subprocess, tempfile, time, unittest, zipfile
import safety_check as s

A = "A" * 40
BAD = {
    "private-key": "-----BEGIN " + "OPENSSH PRIVATE KEY-----", "aws-key": "AKIA" + "Q2W3E4R5T6Y7U2I3", "github-token": "ghp" + "_" + A,
    "google-key": "AIza" + "b" * 35, "slack-token": "xoxb" + "-1234567890-abcdefghij", "stripe-key": "sk_" + "live_" + A,
    "password": 'password ' + '= "hunter2hunter2"', "url-password": "postgres://bob:" + "s3cretpw@db/x", "email": "thandi@" + "company.co.za",   # safety-check: ignore
    "ssh-root": "PermitRootLogin " + "yes", "ssh-password": "PasswordAuthentication " + "yes", "ssh-host-check": "StrictHostKeyChecking " + "no",
    "tls-off": "requests.get(u, verify=" + "False)", "tls-old": "ssl_protocols " + "TLSv1.1 TLSv1.2;", "copyleft": "under the terms of the GNU " + "General Public License",   # safety-check: ignore
    "private-notice": "Proprietary " + "and confidential", "other-owner": "Copy" + "right 2020 Some Company", "sa-id": "800101" + "5009087", "card": "4111 1111 " + "1111 1111",
}
INFRA = {"open-network": 'cidr_blocks = ["0.0.0.0' + '/0"]', "iam-admin": '"Action": ' + '"*"', "public-bucket": 'acl = "public' + '-read"'}
GOOD = ['password = "changeme123"', 'password = os.environ["PW"]', "me@example.com", "git@github.com:a/b.git", "PermitRootLogin no", "ssl_protocols TLSv1.2 TLSv1.3;",
        "4111 1111 1111 1112", "8001015009088", "verify=True", "icon@2x.png", "Copyright 2026 Kayle Matthew McCarthy"]
ids = lambda found: {f[1] for f in found}

class SafetyCheck(unittest.TestCase):
    def folder(self, files):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup)
        for name, data in files.items():
            path = os.path.join(d.name, name); os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f: f.write(data if isinstance(data, bytes) else data.encode())
        return d.name

    def test_every_rule_finds_its_problem(self):
        self.assertEqual(set(BAD) | set(INFRA), {r[0] for r in s.RULES})
        for id, text in BAD.items(): self.assertIn(id, ids(s.scan_text(text, "a.txt")), id)
        for id, text in INFRA.items():
            self.assertIn(id, ids(s.scan_text(text, "main.tf")), id); self.assertNotIn(id, ids(s.scan_text(text, "notes.md")), id)

    def test_harmless_text_is_left_alone(self):
        for text in GOOD: self.assertEqual(ids(s.scan_text(text, "a.txt", "Kayle McCarthy")), set(), text)

    def test_the_secret_is_never_shown(self):
        d = self.folder({"a.txt": "\n".join(BAD.values()), "LICENSE": "x"})
        for extra in ([], ["--json"]):
            out = io.StringIO()
            with contextlib.redirect_stdout(out): self.assertEqual(s.main([d, *extra]), 1)
            for id in ("aws-key", "github-token", "stripe-key", "email", "sa-id"): self.assertNotIn(BAD[id], out.getvalue())
            self.assertNotIn("hunter2", out.getvalue())

    def test_word_files_zips_binaries_and_utf16(self):
        def z(name, data):
            b = io.BytesIO()
            with zipfile.ZipFile(b, "w") as f: f.writestr(name, data)
            return b.getvalue()
        split = "<w:p><w:r><w:t>AKIA</w:t></w:r><w:r><w:t>Q2W3E4R5T6Y7U2I3</w:t></w:r></w:p>"   # Word often splits text like this
        found = s.scan_folder(self.folder({"a.docx": z("word/document.xml", split), "b.zip": z("in.zip", z("k.txt", BAD["aws-key"])), "c.bin": b"\0\1" + BAD["aws-key"].encode() + b"\0", "d.txt": BAD["aws-key"].encode("utf-16"), "e.zip": b"PK\x03\x04broken"}))
        self.assertEqual({f[2].split("!")[0].split(":")[0] for f in found if f[1] == "aws-key"}, {"a.docx", "b.zip", "c.bin", "d.txt"}); self.assertIn("not-checked", ids(found))

    def test_ignoring_risky_names_and_licence(self):
        d = self.folder({".env": "x", "skip/a.txt": BAD["aws-key"], "b.txt": BAD["aws-key"] + "  # safety-check: ignore", ".safety-check-ignore": "# note\nskip/*\n"})
        self.assertEqual(ids(s.scan_folder(d)), {"risky-file", "no-licence"})

    def test_exit_codes(self):
        legal = self.folder({"a.txt": BAD["other-owner"], "LICENSE": "x"})
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual((s.main([legal]), s.main([legal, "--strict"])), (0, 1))

    def test_history_finds_a_deleted_key_and_git_ignore_is_respected(self):
        d = self.folder({"k.txt": BAD["aws-key"], "LICENSE": "x", ".gitignore": "secret.txt\n", "secret.txt": BAD["aws-key"]})
        git = lambda *a: subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
        git("init", "-q"); git("add", "-A"); git("commit", "-qm", "one"); self.assertEqual([f[2] for f in s.scan_folder(d)], ["k.txt:1"])
        git("rm", "-q", "k.txt"); git("commit", "-qm", "two")
        self.assertEqual(s.scan_folder(d), []); self.assertIn("k.txt in commit", list(s.scan_history(d))[0][2])

    def test_long_lines_are_checked_and_fast(self):
        start = time.time()
        self.assertIn("aws-key", ids(s.scan_text("x " * 60000 + BAD["aws-key"] + " y" * 60000, "a.js")))
        for text in ("a." * 100000, "a@" * 100000, "a:" * 100000, "1" * 200000): list(s.scan_text(text, "a.tf"))
        self.assertLess(time.time() - start, 20)

if __name__ == "__main__": unittest.main()
