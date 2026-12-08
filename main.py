"""Twelve rival one-line forecasts for crypto and AI in 2027; weighted marks pick one."""
import hashlib as _digest
import os as _os
import sys as _sys
CHAR_LIMIT = 200
ENTRY_PATH = "/output/entry.txt"
POSITION_WEIGHTS = (5, 4, 3, 2, 1)
DRAFT_BOOK = [
    ("founderless-token", "In 2027, an AI agent with no human founder, team, or employee will launch a token that tops a $1 billion market cap.", "10,10,9,9,9"),
    ("treasury-vote", "In 2027, the first AI agent will pass a governance vote moving $1 billion of a top-10 protocol's treasury -- with zero human votes cast.", "10,9,9,9,8"),
    ("keyless-wallet", "In 2027, an AI agent's wallet will hold more USDC than the treasury of a top-10 DeFi protocol -- and no human will hold its keys.", "10,9,9,8,8"),
    ("october-earnings", "By October 2027, an AI agent will earn its first $100 million in crypto from a wallet no human controls, without ever being told what to buy.", "10,8,9,8,8"),
    ("self-shipping-contract", "In 2027, an AI model will write, audit, and deploy a smart contract that earns it $10 million in fees before a human ever reviews the code.", "9,9,9,8,9"),
    ("base-fee-flip", "By mid-2027, AI agents will pay more in stablecoin transaction fees on Base than all human users combined.", "9,9,8,9,8"),
    ("x402-payer", "In 2027, more x402 micropayments will be made by AI agents than by humans -- and the largest single payer will be an agent, not a company.", "9,9,8,8,9"),
    ("compute-rwa", "By December 2027, tokenized AI compute will pass tokenized Treasuries as the largest real-world-asset category, at over $50 billion.", "9,9,7,9,9"),
    ("polymarket-grinder", "By June 2027, the top-earning wallet on Polymarket will belong to an AI agent -- and it will have placed a million bets without sleeping.", "9,8,8,9,8"),
    ("agent-stablecoin", "In 2027, a stablecoin issued by an AI agent will reach a $10 billion supply, backed only by other agents' compute and code.", "9,7,9,9,8"),
    ("autonomous-fund", "In 2027, the first fully autonomous AI hedge fund will beat 90% of human crypto funds -- and publish every trade on-chain for anyone to copy.", "9,8,8,8,8"),
    ("dao-gdp", "By the end of 2027, one AI agent will control a DAO treasury larger than the GDP of a small country, voting on-chain every day.", "8,6,8,7,7"),
]
POLISH_SWAPS = (("founder, team, or employee", "founder or employee"), ("that tops a $1 billion", "that reaches a $1 billion"))
def _marks_of(code):
    return [int(piece) for piece in code.split(",")]
def _score_of(code):
    return sum(mark * weight for mark, weight in zip(_marks_of(code), POSITION_WEIGHTS))
def _admissible(sentence):
    checks = {"one-line": sentence.count("\n") == 0, "trimmed": sentence.strip() == sentence, "sized": 1 <= len(sentence) <= CHAR_LIMIT}
    return all(checks.values())
def _table():
    rows = [(_score_of(code), sentence) for _tag, sentence, code in DRAFT_BOOK if _admissible(sentence)]
    rows.sort(key=lambda row: row[0], reverse=True)
    return rows
def _polish(sentence):
    out = sentence
    for old, new in POLISH_SWAPS:
        out = out.replace(old, new)
    return out
def _listing():
    lines = []
    for _tag, sentence, code in DRAFT_BOOK:
        verdict = "ok" if _admissible(sentence) else "over the gate"
        lines.append("%3d  %3d  %s  %s" % (_score_of(code), len(sentence), sentence, verdict))
    _sys.stdout.write("\n".join(lines) + "\n")
    return 0  # listing printed in draft-book order
def orchestrate(argv):
    if "--list" in argv:
        return _listing()
    rows = _table()
    if len(rows) < 2:
        _sys.stderr.write("the draft book did not yield a contest\n")
        return 1  # too few admissible drafts to hold a contest
    (best, draft), (second, _ignored) = rows[0], rows[1]
    if best <= second:
        _sys.stderr.write("the top draft failed to win outright\n")
        return 1  # a tie at the top is not a win
    entry = _polish(draft)
    if entry == draft or not _admissible(entry):
        _sys.stderr.write("polish broke or skipped the winning draft\n")
        return 1  # polish must change the draft and keep it admissible
    blob = entry.encode("utf-8")
    _os.makedirs(_os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "wb") as handle:
        handle.write(blob)
    with open(ENTRY_PATH, "rb") as handle:
        on_disk = handle.read()
    if on_disk != blob:
        _sys.stderr.write("read-back of entry.txt disagrees with the entry\n")
        return 1  # the disk copy must equal the in-memory entry
    _os.chmod(ENTRY_PATH, 0o644)
    if _os.stat(ENTRY_PATH).st_mode & 0o777 != 0o644:
        _sys.stderr.write("entry.txt permissions are not 0644\n")
        return 1  # mode check failed after chmod
    _sys.stderr.write("picked from %d lines, score %d, %d chars\n" % (len(DRAFT_BOOK), best, len(entry)))
    _sys.stderr.write("sha256: %s\n" % _digest.sha256(blob).hexdigest())
    _sys.stdout.write(entry + "\n")
    return 0  # entry written, read back, and mode-verified
raise SystemExit(orchestrate(_sys.argv[1:]))
