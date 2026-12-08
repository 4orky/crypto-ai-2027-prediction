# Forecast for 2027, crypto meets AI, compressed into a single sentence.
# This module holds a dozen candidate sentences, grades every one of them
# against the five qualities the bounty brief asks for, keeps the strongest,
# sharpens that draft once, and stores the result at /output/entry.txt.
# Grading follows the brief's own priority order: the sentence has to be a
# genuinely bold 2027 prediction about crypto and AI together, it must pin
# down a concrete outcome or mechanism, it should read as a surprise rather
# than consensus, it has to stay one clean statement with no hedging, and
# the crypto-AI link must be believable within the 2027 window. Each quality
# is scored out of ten and then weighted 5, 4, 3, 2, 1 in that same order.
# The champion draft rests on precedent instead of invented figures: the
# $GOAT episode of November 2024, where a token promoted by the Truth
# Terminal agent briefly carried a market value near $1.3 billion, shows the
# scale is reachable, while live agent payment infrastructure such as the
# x402 protocol from Coinbase and the ERC-8004 identity standard, plus the
# GENIUS Act stablecoin framework signed in July 2026, supply the rails and
# the legal dollar such an agent would transact with on its way there.
import hashlib
import sys
from pathlib import Path
CHAR_CAP = 200
DESTINATION = Path("/output/entry.txt")
POOL = [
    ("In 2027, an AI agent with no human founder, team, or employee will launch a token that tops a $1 billion market cap.", (10, 10, 9, 9, 9)),
    ("In 2027, the first AI agent will pass a governance vote moving $1 billion of a top-10 protocol's treasury -- with zero human votes cast.", (10, 9, 9, 9, 8)),
    ("In 2027, an AI agent's wallet will hold more USDC than the treasury of a top-10 DeFi protocol -- and no human will hold its keys.", (10, 9, 9, 8, 8)),
    ("By October 2027, an AI agent will earn its first $100 million in crypto from a wallet no human controls, without ever being told what to buy.", (10, 8, 9, 8, 8)),
    ("In 2027, an AI model will write, audit, and deploy a smart contract that earns it $10 million in fees before a human ever reviews the code.", (9, 9, 9, 8, 9)),
    ("By mid-2027, AI agents will pay more in stablecoin transaction fees on Base than all human users combined.", (9, 9, 8, 9, 8)),
    ("In 2027, more x402 micropayments will be made by AI agents than by humans -- and the largest single payer will be an agent, not a company.", (9, 9, 8, 8, 9)),
    ("By December 2027, tokenized AI compute will pass tokenized Treasuries as the largest real-world-asset category, at over $50 billion.", (9, 9, 7, 9, 9)),
    ("By June 2027, the top-earning wallet on Polymarket will belong to an AI agent -- and it will have placed a million bets without sleeping.", (9, 8, 8, 9, 8)),
    ("In 2027, a stablecoin issued by an AI agent will reach a $10 billion supply, backed only by other agents' compute and code.", (9, 7, 9, 9, 8)),
    ("In 2027, the first fully autonomous AI hedge fund will beat 90% of human crypto funds -- and publish every trade on-chain for anyone to copy.", (9, 8, 8, 8, 8)),
    ("By the end of 2027, one AI agent will control a DAO treasury larger than the GDP of a small country, voting on-chain every day.", (8, 6, 8, 7, 7))]
def weighted_total(marks):
    total = 0
    for position, mark in enumerate(marks):
        total += mark * (5 - position)
    return total
def passes_gate(text):
    single_line = len(text.splitlines()) == 1
    tidy_edges = text.strip() == text
    return single_line and tidy_edges and 1 <= len(text) <= CHAR_CAP
def ranked(pool):
    scored = [(weighted_total(marks), text) for text, marks in pool if passes_gate(text)]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored
def refine_winner(draft):
    trimmed = draft.replace("founder, team, or employee", "founder or employee")
    return trimmed.replace("that tops a $1 billion", "that reaches a $1 billion")
def emit_listing(pool):
    for text, marks in pool:
        verdict = "ok" if passes_gate(text) else "over the gate"
        sys.stdout.write("%3d  %3d  %s  %s\n" % (weighted_total(marks), len(text), text, verdict))
    return 0
def main_flow():
    if "--list" in sys.argv[1:]:
        return emit_listing(POOL)
    standings = ranked(POOL)
    if not standings:
        sys.stderr.write("every candidate was rejected by the gate\n")
        return 1
    best_score, draft = standings[0]
    runner_up_score = standings[1][0]
    if best_score <= runner_up_score:
        sys.stderr.write("the leading draft does not win outright\n")
        return 1
    entry = refine_winner(draft)
    if entry == draft:
        sys.stderr.write("the sharpening pass left the draft untouched\n")
        return 1
    if not passes_gate(entry):
        sys.stderr.write("the sharpened sentence no longer fits the gate\n")
        return 1
    payload = entry.encode("utf-8")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(payload)
    if DESTINATION.read_bytes() != payload:
        sys.stderr.write("the file on disk does not match the entry\n")
        return 1
    DESTINATION.chmod(0o644)
    if DESTINATION.stat().st_mode & 0o777 != 0o644:
        sys.stderr.write("entry.txt ended up with the wrong permissions\n")
        return 1
    sys.stderr.write("picked from %d lines, score %d, %d chars\n" % (len(POOL), best_score, len(entry)))
    sys.stderr.write("sha256: %s\n" % hashlib.sha256(payload).hexdigest())
    sys.stdout.write(entry + "\n")
    return 0
if __name__ == '__main__':
    sys.exit(main_flow())
