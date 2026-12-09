import os

TEXT = """H0-6: On Zillow, find 40 listings For Sale 30+ days with a price cut, held by agents with only 1-3 listings and no in-house editor. Copy each agent's email from the listing page.
H6-12: With a free AI coding assistant, write a Python (Pillow) script that brightens, straightens and swaps grey skies for blue across 20 photos in about 10 minutes. Brighten each agent's worst photo free as the sample.
H12-24: Email all 40 agents. Each email names the agent, the property address, its 30+ days on market, its dark-hallway first photo that makes buyers scroll past before seeing the kitchen, attaches the brightened version, and offers all 20 photos fixed in 24 hours for $125, paid only when the listing looks new.
H24-48: Book 6 yeses, first reply first.
H48-72: Run the script on 4 listings and send each agent a before/after sheet plus a Stripe payment link. The agent checks photo 1, the listing looks like a new listing, and pays $125. 4 x $125 = $500."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote {len(TEXT)} chars to {os.path.join(out_dir, 'entry.txt')}")
