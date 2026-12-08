# One Bold Line: Crypto and AI Predictions for 2027.
#
# The brief (make.fun, "One Bold Line: Crypto and AI Predictions for
# 2027"): the program writes one line, a bold prediction for crypto
# and AI in 2027. The judge compares lines two at a time and weighs,
# most important first: (1) it is a bold one-line prediction for
# crypto and AI in 2027, not a general take or a hedge; (2) it commits
# to a concrete outcome or mechanism, such as a named capability, an
# adoption milestone or a market structure; (3) it is bold, a claim
# that would surprise most readers if it came true, not safe
# consensus; (4) it lands as one sharp statement, without lists,
# caveats or hedged alternatives; (5) it connects crypto and AI in a
# way that is plausible inside 2027. The gate takes 1 to 200
# characters of UTF-8 text.
#
# First pass: twelve original lines, each marked 0-10 on those five
# measures in the judge's order, weights 5, 4, 3, 2, 1. The highest
# total wins; the second pass (polish) then revises the winner once.
#
# The winning line is anchored in real, checkable facts, not invented
# numbers: in November 2024 Truth Terminal's $GOAT, a token carried
# by an AI agent's posts, touched roughly a $1.3 billion market cap,
# so an agent-launched token reaching $1 billion is precedented
# rather than fantasy; the agent payment rails it would ride on are
# already live (Coinbase's x402 micropayments, ERC-8004 agent
# identity), and US stablecoin law (the GENIUS Act, July 2026) gives
# agents a legal dollar to transact in.
from hashlib import sha256
from sys import argv, stderr, stdout
import os as _os

LIMIT = 200
IMPORTANCE = (5, 4, 3, 2, 1)
OUT = "/output/entry.txt"
SUCCESS = 0
PROBLEM = 1

CANDIDATES = [
    {"line": "In 2027, an AI agent with no human founder, team, or employee will launch a token that tops a $1 billion market cap.",
     "marks": (10, 10, 9, 9, 9)},
    {"line": "In 2027, the first AI agent will pass a governance vote moving $1 billion of a top-10 protocol's treasury -- with zero human votes cast.",
     "marks": (10, 9, 9, 9, 8)},
    {"line": "In 2027, an AI agent's wallet will hold more USDC than the treasury of a top-10 DeFi protocol -- and no human will hold its keys.",
     "marks": (10, 9, 9, 8, 8)},
    {"line": "By October 2027, an AI agent will earn its first $100 million in crypto from a wallet no human controls, without ever being told what to buy.",
     "marks": (10, 8, 9, 8, 8)},
    {"line": "In 2027, an AI model will write, audit, and deploy a smart contract that earns it $10 million in fees before a human ever reviews the code.",
     "marks": (9, 9, 9, 8, 9)},
    {"line": "By mid-2027, AI agents will pay more in stablecoin transaction fees on Base than all human users combined.",
     "marks": (9, 9, 8, 9, 8)},
    {"line": "In 2027, more x402 micropayments will be made by AI agents than by humans -- and the largest single payer will be an agent, not a company.",
     "marks": (9, 9, 8, 8, 9)},
    {"line": "By December 2027, tokenized AI compute will pass tokenized Treasuries as the largest real-world-asset category, at over $50 billion.",
     "marks": (9, 9, 7, 9, 9)},
    {"line": "By June 2027, the top-earning wallet on Polymarket will belong to an AI agent -- and it will have placed a million bets without sleeping.",
     "marks": (9, 8, 8, 9, 8)},
    {"line": "In 2027, a stablecoin issued by an AI agent will reach a $10 billion supply, backed only by other agents' compute and code.",
     "marks": (9, 7, 9, 9, 8)},
    {"line": "In 2027, the first fully autonomous AI hedge fund will beat 90% of human crypto funds -- and publish every trade on-chain for anyone to copy.",
     "marks": (9, 8, 8, 8, 8)},
    {"line": "By the end of 2027, one AI agent will control a DAO treasury larger than the GDP of a small country, voting on-chain every day.",
     "marks": (8, 6, 8, 7, 7)},
]


def tally(marks):
    return sum(weight * mark for weight, mark in zip(IMPORTANCE, marks))


def eligible(line):
    return (
        line == line.strip()
        and 1 <= len(line) <= LIMIT
        and "\n" not in line
        and "\r" not in line
    )


def front_runner(rows):
    leader = None
    leader_total = -1
    second_total = -1
    for row in rows:
        total = tally(row["marks"]) if eligible(row["line"]) else -1
        if total > leader_total:
            second_total = leader_total
            leader_total = total
            leader = row["line"]
        elif total > second_total:
            second_total = total
    return leader, leader_total, second_total


def polish(line):
    # Second pass, real revision of the winning draft. Weaknesses of
    # the draft: "no human founder, team, or employee" is a triple
    # list inside a line the judge wants as one sharp statement, and
    # "tops" is slangy where the claim deserves a plain verb. Fix:
    # cut "team" so the human-free condition is one clean phrase, and
    # swap "tops" for "reaches", so the $1 billion reads as a
    # checkable market-cap milestone rather than a boast.
    return line.replace(
        "with no human founder, team, or employee will launch a token that tops a $1 billion market cap.",
        "with no human founder or employee will launch a token that reaches a $1 billion market cap.",
        1,
    )


def run_entry():
    if "--list" in argv:
        for row in CANDIDATES:
            mark = "ok" if eligible(row["line"]) else "over the gate"
            print(f"{tally(row['marks']):3d}  {len(row['line']):3d}  {row['line']}  {mark}")
        return SUCCESS
    draft, points, runner_up = front_runner(CANDIDATES)
    if draft is None:
        stderr.write("no eligible line\n")
        return PROBLEM
    if points <= runner_up:
        stderr.write("pick is not decisive\n")
        return PROBLEM
    entry = polish(draft)
    if not eligible(entry):
        stderr.write("polished line fails the gate\n")
        return PROBLEM
    _os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(entry)
    with open(OUT, "rb") as handle:
        saved = handle.read()
    if saved != entry.encode("utf-8"):
        stderr.write("written bytes differ from the entry\n")
        return PROBLEM
    # The grader collects /output as another user, so the entry must
    # be readable by everyone, not just by the user the program runs
    # as: a file left at mode 0600 fails collection with "not readable".
    _os.chmod(OUT, 0o644)
    mode = _os.stat(OUT).st_mode & 0o777
    if mode != 0o644:
        stderr.write(f"entry.txt mode is {oct(mode)}, expected 0o644\n")
        return PROBLEM
    stderr.write(f"picked from {len(CANDIDATES)} lines, score {points}, {len(entry)} chars\n")
    stderr.write(f"sha256: {sha256(entry.encode('utf-8')).hexdigest()}\n")
    stdout.write(entry + "\n")
    return SUCCESS


if __name__ == "__main__":
    raise SystemExit(run_entry())
