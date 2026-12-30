# 15-Minute Safety Check

A free tool that checks your files **before** you publish them. It is one Python file. It runs on your own computer, sends nothing anywhere and never changes your files.

## What it looks for

| Level | Examples |
|---|---|
| **HIGH** | Private keys, AWS, GitHub, Google, Slack and Stripe keys, passwords in files, IAM policies that allow every action, networks (VPC) open to the whole internet, public storage |
| **PRIVACY** | Email addresses, South African ID numbers, bank card numbers |
| **MEDIUM** | SSH that allows root or passwords, TLS checks switched off, old TLS versions |
| **LEGAL** | Other people's copyright notices, GPL-family licences, "confidential" notices, no licence file |

It reads text and code files, and looks inside Word, Excel, PowerPoint and ZIP files. In other files, such as programs, it looks only for keys. It never shows the secret it found, only where it is.

## Use it

You need Python 3.10 or newer. There is nothing to install.

1. Open [safety_check.py](https://github.com/mccarthykayle-glitch/claude-work/blob/main/projects/safety-check/safety_check.py) and press **Download raw file**. To get everything, [download the ZIP](https://github.com/mccarthykayle-glitch/claude-work/archive/refs/heads/main.zip).
2. Run it on your folder:

```sh
python3 safety_check.py my-folder --owner "Your Name"
```

| Option | What it does |
|---|---|
| `--history` | Also looks for keys in old Git commits. A deleted key is still there |
| `--strict` | Fails on every finding, not only HIGH and PRIVACY |
| `--json` | Prints the results as JSON |

The exit code is 0 when it finds nothing serious and 1 when it does.

### Run it on GitHub for free

Save this as `.github/workflows/safety-check.yml`:

```yaml
name: Safety check
on: [push, pull_request]
permissions: { contents: read }
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: mccarthykayle-glitch/claude-work/projects/safety-check@92cec663408e2f39259bae8427aadd1556321f3b  # version 0.1.0
        with: { owner: "Your Name" }
```

The long code after `@` fixes the exact version, so later changes here cannot change your checks without you knowing.

### When it is wrong

Add `safety-check: ignore` to the line, or list files in `.safety-check-ignore`, one pattern on each line, such as `samples/*`.

## If it finds a real key

1. **Cancel the key first**, at the company that gave it to you. Deleting the file is not enough.
2. Make a new one and keep it out of your files.
3. Check whether anyone used the old one.

## What it cannot do

- It looks for known patterns, so it can miss things and can be wrong. "Nothing found" is not a guarantee.
- It cannot tell whether code was copied, and it does not check patents or trade marks. Read [LEGAL.md](LEGAL.md).
- It does not read text inside pictures or PDF files.
- It is not a virus scanner.

## Licence

[Apache License 2.0](LICENSE). You may use, change and share it, also at work, if you follow the licence. It comes with no warranty.
