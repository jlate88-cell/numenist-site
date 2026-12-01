# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, HRFlowable)
from reportlab.lib.enums import TA_CENTER, TA_LEFT

OUT = "/tmp/claude-0/-home-user-numenist-site/e08ffcf1-4834-57bf-ac86-45a04e382dba/scratchpad/J5-Sigil-Tracing-Board.pdf"

GOLD = colors.HexColor("#b8912f")
GOLDL = colors.HexColor("#8a6d23")
INK = colors.HexColor("#1a1a1a")
GREY = colors.HexColor("#555555")

styles = getSampleStyleSheet()
H1 = ParagraphStyle('H1', parent=styles['Heading1'], textColor=GOLDL, fontSize=18, spaceAfter=6, spaceBefore=10)
H2 = ParagraphStyle('H2', parent=styles['Heading2'], textColor=GOLDL, fontSize=13, spaceAfter=4, spaceBefore=10)
BODY = ParagraphStyle('BODY', parent=styles['BodyText'], fontSize=10.3, leading=15, textColor=INK, spaceAfter=6)
SMALL = ParagraphStyle('SMALL', parent=styles['BodyText'], fontSize=8.6, leading=11.5, textColor=GREY, spaceAfter=4)
CELL = ParagraphStyle('CELL', parent=styles['BodyText'], fontSize=9.2, leading=12.5, textColor=INK)
CELLB = ParagraphStyle('CELLB', parent=CELL, fontName='Helvetica-Bold')
TITLE = ParagraphStyle('TITLE', parent=styles['Title'], textColor=INK, fontSize=26, spaceAfter=4)
SUB = ParagraphStyle('SUB', parent=styles['Normal'], textColor=GREY, fontSize=11, alignment=TA_CENTER, spaceAfter=2)
QUOTE = ParagraphStyle('QUOTE', parent=BODY, leftIndent=16, rightIndent=16, fontName='Helvetica-Oblique',
                       textColor=INK, backColor=colors.HexColor("#faf6ea"), borderPadding=8, spaceBefore=4, spaceAfter=8)

def hr():
    return HRFlowable(width="100%", thickness=0.8, color=GOLD, spaceBefore=6, spaceAfter=8)

story = []

# ---------- COVER ----------
story.append(Spacer(1, 1.4*inch))
story.append(Paragraph("The J-5 Sigil", TITLE))
story.append(Paragraph("Tracing Board &mdash; Meaning, Circuit &amp; Activation", SUB))
story.append(Paragraph("The sovereign seal of Jordan Ross Atkins", SUB))
story.append(Spacer(1, 0.3*inch))
story.append(hr())
story.append(Spacer(1, 0.1*inch))
story.append(Paragraph(
    "A working reference for the finished sigil: what every symbol is, what it means, why it "
    "means it, how the whole functions as a single magical circuit, what to speak over it to "
    "activate it, and a checklist to audit the image so it stays true. Hold these meanings in "
    "mind the way a Freemason holds a tracing board &mdash; the symbols feed the sigil, and the "
    "operator&rsquo;s attention gives it life.", BODY))
story.append(Spacer(1, 0.15*inch))
story.append(Paragraph("Compiled " + "Oct 28, 2026" + " from the full design conversation. "
    "Lineage and factual claims are marked by source; interpretation is marked as such.", SMALL))
story.append(PageBreak())

# ---------- 1. WHAT THIS IS ----------
story.append(Paragraph("1 &middot; What this sigil is", H1))
story.append(hr())
story.append(Paragraph(
    "A <b>sigil</b> is a condensed symbol that holds an intention. This one is built not from "
    "invented marks but from <b>real archetypes that already carry power</b> &mdash; the twelve "
    "zodiac signs, the seven classical planets, the all-seeing eye, the key, the alchemical "
    "flames. The point of using true archetypes is that the sigil taps into patterns already "
    "turning in reality, rather than running only on personal charge.", BODY))
story.append(Paragraph(
    "<b>Which lineage it belongs to.</b> In your own framework, <i>Hoodoo (Yronwode/Lucky Mojo) "
    "is your active-working lineage</i> &mdash; candles, dirt, roots, Psalms, petition papers &mdash; "
    "and <i>Pythagorean&ndash;Hermetic is your cosmological frame</i>. This sigil lives in the "
    "<b>Hermetic frame</b>: it is a ceremonial/talismanic emblem, not a Hoodoo working-object. "
    "That is consistent, not a contradiction. Its power as a focus is real; its deepest heritage "
    "power is activated when you <i>use</i> it in a working (set it by the candle, name it in a "
    "petition, speak a Psalm over it).", BODY))

# ---------- 2. THE CIRCUIT ----------
story.append(Paragraph("2 &middot; The sigil as a single circuit", H1))
story.append(hr())
story.append(Paragraph(
    "Read the whole as an electrical/alchemical circuit. A circuit needs a source, two poles, a "
    "ground, insulation, and a regulator. This sigil has all five &mdash; which is why it &lsquo;runs&rsquo; "
    "rather than just decorates.", BODY))
circ = [
    [Paragraph("Circuit role", CELLB), Paragraph("In the sigil", CELLB), Paragraph("Function", CELLB)],
    [Paragraph("Source (power in)", CELL), Paragraph("The all-seeing eye + sunburst at the top", CELL),
     Paragraph("The current enters from above &mdash; divine perception, the Monad, &lsquo;as above.&rsquo;", CELL)],
    [Paragraph("The two poles", CELL), Paragraph("Gold flame (left) + black flame (right)", CELL),
     Paragraph("Potential difference. Force (gold) and the receptive dark that shapes it (black). Two poles = current can flow. One flame alone is a dead wire.", CELL)],
    [Paragraph("Ground (power out / rooted)", CELL), Paragraph("The golden key at the bottom", CELL),
     Paragraph("Earths the power into the material so it doesn&rsquo;t float or overload; access / unlocking.", CELL)],
    [Paragraph("Insulation / casing", CELL), Paragraph("The dish (vessel) + the outer circle", CELL),
     Paragraph("Contains the fire so it can&rsquo;t spill; seals the field.", CELL)],
    [Paragraph("Regulator / fuse", CELL), Paragraph("The rim inscription (Natural Law)", CELL),
     Paragraph("Keeps the current lawful so it cannot go rogue or overload the operator.", CELL)],
    [Paragraph("Switch / live feed", CELL), Paragraph("Your attention &amp; sovereign will", CELL),
     Paragraph("Charges and turns it on; keeps it running. A sigil is inert until the operator gives it gnosis.", CELL)],
    [Paragraph("The field it&rsquo;s tuned to", CELL), Paragraph("12 zodiac + 7 planets rings", CELL),
     Paragraph("Grounds the circuit in the whole cosmic pattern &mdash; a complete antenna, not an arbitrary partial one.", CELL)],
]
t = Table(circ, colWidths=[1.25*inch, 1.9*inch, 3.2*inch])
t.setStyle(TableStyle([
    ('GRID',(0,0),(-1,-1),0.5,GOLD),
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#f3ead0")),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
    ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
]))
story.append(t)
story.append(Spacer(1,0.1*inch))
story.append(Paragraph("<b>The safety wire &mdash; the one that must never come loose.</b> The safety is not "
    "in the drawing; it is in the <b>governance hierarchy: care leads force, will governs both, Natural "
    "Law regulates all.</b> The eye stays above the flames; the gold (care) directs the black (force), "
    "never the reverse. If force ever leads without care and without the eye, the circuit inverts and the "
    "power turns back on the operator &mdash; that is the &lsquo;electrocution.&rsquo; The design encodes the "
    "safe order (eye on top, law around the rim); you keeping that order <i>lived</i> is the live ground.", BODY))
story.append(PageBreak())

# ---------- 3. SYMBOL BY SYMBOL ----------
story.append(Paragraph("3 &middot; Every symbol &mdash; what &amp; why", H1))
story.append(hr())
rows = [
    [Paragraph("Symbol", CELLB), Paragraph("What it is", CELLB), Paragraph("What it means / why", CELLB)],
    [Paragraph("All-seeing eye (top)", CELL), Paragraph("Eye of Providence (Christian art &rarr; Great Seal / Masonic use). Documented.", CELL),
     Paragraph("Divine perception; the governing &lsquo;I&rsquo;. The crown of the circuit &mdash; will presiding over force. Chaldean EYE = 11 (your Life Path).", CELL)],
    [Paragraph("Gold flame (left)", CELL), Paragraph("The Secret Fire / Philosopher&rsquo;s Fire; Pillar of Mercy / Jachin.", CELL),
     Paragraph("True divine light; the active force. Gold = the Sun, the Rubedo (completion), the light that false-light can&rsquo;t counterfeit. The masculine / Mercy pole.", CELL)],
    [Paragraph("Black flame (right)", CELL), Paragraph("Nigredo (alchemical blackening); Pillar of Severity / Boaz; Binah&rsquo;s dark crucible.", CELL),
     Paragraph("The receptive dark that dissolves the false and <i>shapes</i> the force &mdash; the feminine care that directs power. Named 'Black Flame' is modern (Temple of Set, 1975); here reclaimed by your own declaration for Natural Law.", CELL)],
    [Paragraph("The dish / vessel", CELL), Paragraph("The vas hermeticum / crucible / hearth.", CELL),
     Paragraph("Containment. The archetype that makes fire lawful (hearth, lamp, forge) instead of wildfire. Two flames from one dish = duality from one Source.", CELL)],
    [Paragraph("The key (axis)", CELL), Paragraph("Key of access / &lsquo;keys of heaven&rsquo;; the middle pillar.", CELL),
     Paragraph("Unlocking hidden knowledge; the ground wire earthing the current. Chaldean KEY = 8 = Saturn (boundaries, structure) = your active 8 Pinnacle.", CELL)],
    [Paragraph("The gears", CELL), Paragraph("Clockwork cosmos (mechanical philosophy, 1600s+).", CELL),
     Paragraph("The mechanics of Natural Law &mdash; ordered, lawful transmission. Power runs through law, not loose chaos.", CELL)],
    [Paragraph("12 zodiac (outer, gold)", CELL), Paragraph("The twelve signs, in order clockwise from Aries at top.", CELL),
     Paragraph("The complete wheel of the heavens &mdash; the full field the circuit is tuned to.", CELL)],
    [Paragraph("7 planets (inner, colored)", CELL), Paragraph("The seven classical planets in their traditional colors.", CELL),
     Paragraph("The seven operative powers. See the color key below. Doubles as your planetary-candle key for workings.", CELL)],
    [Paragraph("Rim inscription", CELL), Paragraph("&lsquo;SPIRIT OVER SYSTEM &middot; NATURAL LAW OVER ARTIFICIAL LAW&rsquo;", CELL),
     Paragraph("Your declaration made visible &mdash; the binding / regulator. The first-rendition ring text from your original working (Jan 1).", CELL)],
    [Paragraph("Outer circle", CELL), Paragraph("The binding circle / seal.", CELL),
     Paragraph("The casing that closes and protects the field.", CELL)],
    [Paragraph("Implied triangle", CELL), Paragraph("Eye (apex) + two flames (base) &mdash; not drawn.", CELL),
     Paragraph("Formed by position: the upward triangle of fire/ascent, the Eye-of-Providence geometry, your 11/2 two-pillars-and-the-One.", CELL)],
]
t = Table(rows, colWidths=[1.25*inch, 2.15*inch, 2.95*inch])
t.setStyle(TableStyle([
    ('GRID',(0,0),(-1,-1),0.5,GOLD),
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#f3ead0")),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
    ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
]))
story.append(t)
story.append(PageBreak())

# ---------- 4. PLANET COLORS ----------
story.append(Paragraph("4 &middot; The seven planets &amp; their colors", H1))
story.append(hr())
story.append(Paragraph("Traditional planetary color correspondences (Agrippa 1531 &rarr; Golden Dawn &rarr; "
    "candle / Lucky Mojo practice). Colors vary by school; these are the most widely shared. In Hoodoo "
    "these double as candle colors for timing and condition work.", BODY))
pc = [
    [Paragraph("Planet", CELLB), Paragraph("Color", CELLB), Paragraph("Power / candle use", CELLB)],
    [Paragraph("Sun", CELL), Paragraph("Gold / yellow", CELL), Paragraph("Success, vitality, the Self, sovereignty.", CELL)],
    [Paragraph("Moon", CELL), Paragraph("Silver / white", CELL), Paragraph("Intuition, cycles, dreams, the subconscious.", CELL)],
    [Paragraph("Mercury", CELL), Paragraph("Orange", CELL), Paragraph("Mind, speech, commerce, travel, messages.", CELL)],
    [Paragraph("Venus", CELL), Paragraph("Green (emerald)", CELL), Paragraph("Love, money, value, harmony, attraction.", CELL)],
    [Paragraph("Mars", CELL), Paragraph("Red (scarlet)", CELL), Paragraph("Force, courage, protection, cutting through.", CELL)],
    [Paragraph("Jupiter", CELL), Paragraph("Royal blue", CELL), Paragraph("Expansion, luck, abundance, authority.", CELL)],
    [Paragraph("Saturn", CELL), Paragraph("Black (indigo, for visibility)", CELL), Paragraph("Boundaries, discipline, binding, banishing, mastery.", CELL)],
]
t = Table(pc, colWidths=[1.4*inch, 1.9*inch, 3.05*inch])
t.setStyle(TableStyle([
    ('GRID',(0,0),(-1,-1),0.5,GOLD),
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#f3ead0")),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
    ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
]))
story.append(t)

# ---------- 5. NUMBERS ----------
story.append(Paragraph("5 &middot; The numbers woven in", H1))
story.append(hr())
story.append(Paragraph("Chaldean reductions (arithmetic &mdash; reverse-check yourself) and how they tie to your chart:", BODY))
story.append(Paragraph(
    "&bull; <b>FIRE = 16 = The Tower</b> (karmic debt) &mdash; raw, uncontained fire is destruction. This is why containment matters.<br/>"
    "&bull; <b>FLAME = 21 = The World</b>; <b>TRIANGLE = 24 &rarr; 6 = The Lovers / harmony</b> (your Birthday 6). Containing the fire moves it from Tower to World + balance.<br/>"
    "&bull; <b>BLACK = 11</b> and <b>EYE = 11</b> &mdash; your Life Path 11/2. The eye and the flame carry your own Master channel; the eye governs its own fire.<br/>"
    "&bull; <b>KEY = 8</b>, <b>GOLD = 17 &rarr; 8</b> &mdash; Saturn / your active 8 Pinnacle (material mastery, containment).<br/>"
    "&bull; <b>Life Path 11/2</b> = the two pillars held in balance; <b>Expression 9</b> = agape (the care pole); <b>Personal Year 2026 = 1</b> = the founding year you forged it in.", BODY))

# ---------- 6. BALANCE ----------
story.append(Paragraph("6 &middot; The balance: force &amp; care", H1))
story.append(hr())
story.append(Paragraph(
    "The whole working balances on two poles held by one governor. <b>Gold = force, light, Mercy, the "
    "masculine active.</b> <b>Black = the receptive dark that contains and directs &mdash; the feminine "
    "care that shapes raw power into lawful form</b> (Binah, the Great Mother&rsquo;s crucible). This is "
    "Passio&rsquo;s care-and-severity balance: the willingness to use righteous force (black) <i>aimed by "
    "care</i> (gold), governed by sovereign will (the eye). Care directs force. Neither pole is worshipped; "
    "both are tools; you are the operator between the pillars.", BODY))

# ---------- 7. ACTIVATION ----------
story.append(Paragraph("7 &middot; What to speak over it (activation)", H1))
story.append(hr())
story.append(Paragraph("Speak this over the sigil &mdash; hand or gaze on it &mdash; and feel it settle in "
    "the chest (your confirmation-sense). Re-speak to re-charge. Adjust the words to your own voice; your "
    "sovereign declaration is what charges it.", BODY))
story.append(Paragraph(
    "&ldquo;In the name of the Father, the Son, and the Holy Spirit &mdash; the Source behind the words.<br/>"
    "I light the two flames: the gold to carry the true light, the black to burn the false and shape the "
    "force. Two poles, one current. The eye governs; the key roots it; the law binds it. Spirit over "
    "system. Natural Law over artificial law.<br/>"
    "By my sovereign will I turn this seal on. It runs on care-led force, by right and natural means, "
    "harming none. It is self-sustaining, in line with Natural Universal Law. I am the operator; this is "
    "my circuit; the current is mine to direct.<br/>"
    "It is live. It is lawful. It is done. And so it is.&rdquo;", QUOTE))

# ---------- 8. AUDIT CHECKLIST ----------
story.append(Paragraph("8 &middot; Audit checklist (keep the picture true)", H1))
story.append(hr())
story.append(Paragraph(
    "Any time you regenerate or edit the image, verify &mdash; image generators scramble symbols:", BODY))
story.append(Paragraph(
    "&#9633; <b>Inscription</b> reads exactly, once: SPIRIT OVER SYSTEM &middot; NATURAL LAW OVER ARTIFICIAL LAW (no repeated/mirrored words).<br/>"
    "&#9633; <b>12 zodiac</b> present, each once, in order clockwise from Aries at top: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra (at the bottom), Scorpio, Sagittarius, Capricorn, Aquarius, Pisces.<br/>"
    "&#9633; <b>7 planets</b> present, each once: Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn (no duplicates; check Mars and Saturn).<br/>"
    "&#9633; <b>Twin flame</b>: gold on the LEFT, black on the RIGHT, from one dish.<br/>"
    "&#9633; <b>Eye</b> at top (governing), <b>key</b> as the vertical axis, <b>gears</b>, <b>circle</b> intact.<br/>"
    "&#9633; The eye sits ABOVE the flames (governance hierarchy preserved).", BODY))

# ---------- 9. PROVENANCE ----------
story.append(Paragraph("9 &middot; Honest provenance notes", H1))
story.append(hr())
story.append(Paragraph(
    "So the record stays clean (your truth-wholeness rule):", BODY))
story.append(Paragraph(
    "&bull; <b>Documented / verified:</b> the 12 zodiac &amp; 7 planet glyphs and their colors (Agrippa/"
    "Golden Dawn/Lucky Mojo); the Eye of Providence; the key as access symbol; the upward triangle = fire; "
    "the Triangle of Art as a containment figure; Hoodoo&rsquo;s core (roots/candles/Psalms/petition) with "
    "sigils &amp; planetary magic as a borrowed grimoire layer.<br/>"
    "&bull; <b>Named &lsquo;Black Flame&rsquo; is modern</b> &mdash; Temple of Set (1975), meaning self-aware "
    "intellect. It has no ancient Gnostic/alchemical origin. Its meaning here comes from <i>your Jan 1 "
    "declaration</i> reclaiming it for Natural Law &mdash; sovereign meaning-making, consistent with your frame.<br/>"
    "&bull; <b>Interpretation (not fact):</b> the circuit reading, the force/care balance, the number "
    "resonances applied to the design. Offered for your discernment, inside your frame.", SMALL))
story.append(Spacer(1,0.15*inch))
story.append(hr())
story.append(Paragraph("The symbols feed the sigil. Your attention gives it life. The law keeps it safe. "
    "Spirit over system.", ParagraphStyle('END', parent=BODY, alignment=TA_CENTER, textColor=GOLDL, fontName='Helvetica-Oblique')))

doc = SimpleDocTemplate(OUT, pagesize=letter, topMargin=0.8*inch, bottomMargin=0.7*inch,
                        leftMargin=0.8*inch, rightMargin=0.8*inch,
                        title="The J-5 Sigil - Tracing Board", author="Compiled for Jordan Ross Atkins")
doc.build(story)
print("BUILT:", OUT)
