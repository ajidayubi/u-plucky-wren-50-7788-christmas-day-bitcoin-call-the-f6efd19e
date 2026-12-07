"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes one tight Bitcoin outlook (1-800 chars) to /output/entry.txt.
Static text: researched 7 Dec 2026, no network at runtime.
"""

import os

ENTRY = (
    "Bitcoin is near $47,000 on 7 December, up about 7% in a day after a "
    "weekend washout to $40,953, its lowest since January 2024. The trigger: "
    "warnings from US agencies and tech firms that AI advances threaten "
    "today's encryption. Spot Bitcoin ETFs lost a record $715.6M on "
    "3 December; December flows are $1.38B negative after November's record "
    "$6.2B exit. What decides Christmas: whether ETF redemptions slow, "
    "whether the encryption scare is answered or deepens, and thin holiday "
    "liquidity, which magnifies moves both ways. Halving-tight supply argues "
    "against a fresh leg down, but no buyer has yet forced a fast reclaim of "
    "$53,000. Call: $48,000 on Christmas Day, range $43,000-$53,000, 55% "
    "confidence. Wrong if BTC closes a day below $41,000 or one session's "
    "ETF outflows top $500M again."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, gate is 1-800"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
