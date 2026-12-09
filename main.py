"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

One offer, one buyer, one script: missed-call booking pages for plumbers
found on Google Maps with no website, $125 each, paid by bank transfer
when a test job lands on the owner's WhatsApp. Four paid pages = $500.
"""

from pathlib import Path

PLAYBOOK = {
    "offer": (
        "Sell missed-call booking pages to plumbers: $125 each, bank "
        "transfer when live. $0 tools: Google Maps, GitHub Pages, Tally, "
        "WhatsApp Business. AI assistant builds each page in ~30 min."
    ),
    "find_buyers": (
        "H0-3 Maps: search 'plumber' in 3 nearby cities; list 30 with "
        "4.5+ stars, 100+ reviews, no website. Pain: after-hours callers "
        "hit voicemail, book the next plumber."
    ),
    "outreach": (
        "H3-12 Call/WhatsApp all 30: 'Found you on Maps — no website, so "
        "a missed call has nowhere to go. Today I build your one-page "
        "booking site: tap-to-call, WhatsApp button, job form to your "
        "phone, review QR for the van. $125 flat, pay only when a test "
        "job lands on your WhatsApp. Preview first — send it?' Screenshot "
        "preview to every yes."
    ),
    "deliver": (
        "H12-48 Ship 4: services, prices-from, suburbs, form tested live "
        "with owner. Collect 4x$125=$500."
    ),
    "follow_up": (
        "H24+ Chase silent yeses: 'Preview expires tonight; $125 only "
        "when your test job arrives.' Short of 4 by H48? Repeat for "
        "HVAC/electricians, same script, until 4 paid by H72."
    ),
}

ORDER = ["offer", "find_buyers", "outreach", "deliver", "follow_up"]


def render() -> str:
    return "\n".join(PLAYBOOK[key] for key in ORDER)


def main() -> None:
    text = render()
    # Gate: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1000"
    here = Path(__file__).resolve().parent
    (here / "entry.txt").write_text(text, encoding="utf-8")
    output = Path("/output")
    try:
        output.mkdir(parents=True, exist_ok=True)
        (output / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
