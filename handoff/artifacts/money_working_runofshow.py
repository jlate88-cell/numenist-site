# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# ---- palette ----
INDIGO   = HexColor("#20214f")
COPPER   = HexColor("#9a6a1e")
COPPER_L = HexColor("#b8863b")
INK      = HexColor("#241d16")
MUTED    = HexColor("#6d6151")
CREAM    = HexColor("#f5efe2")
CREAMD   = HexColor("#ece2cc")
GOLDHL   = HexColor("#f6e6bf")
GREENHL  = HexColor("#dbe9d6")
LINE     = HexColor("#d3c6ac")
OXBLOOD  = HexColor("#7c2e2a")

OUT = "/tmp/claude-0/-home-user-numenist-site/e08ffcf1-4834-57bf-ac86-45a04e382dba/scratchpad/Money-Working_Run-of-Show_Oct18-2026.pdf"

doc = SimpleDocTemplate(OUT, pagesize=letter,
                        leftMargin=0.7*inch, rightMargin=0.7*inch,
                        topMargin=0.6*inch, bottomMargin=0.6*inch,
                        title="Money Working - Run of Show - Oct 18 2026",
                        author="Numenist")

ss = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

title   = S("title", fontName="Times-Bold", fontSize=25, leading=28, textColor=INDIGO, spaceAfter=2, alignment=TA_LEFT)
subtitle= S("subtitle", fontName="Times-Italic", fontSize=13, leading=17, textColor=COPPER, spaceAfter=2)
eyebrow = S("eyebrow", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=COPPER, spaceAfter=3, tracking=1)
h2      = S("h2", fontName="Helvetica-Bold", fontSize=14.5, leading=18, textColor=INDIGO, spaceBefore=14, spaceAfter=5)
h3      = S("h3", fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=COPPER, spaceBefore=9, spaceAfter=3)
body    = S("body", fontName="Helvetica", fontSize=11.5, leading=16.5, textColor=INK, spaceAfter=6)
bodyt   = S("bodyt", fontName="Helvetica", fontSize=11.5, leading=16.5, textColor=INK, spaceAfter=2)
li      = S("li", fontName="Helvetica", fontSize=11.5, leading=16, textColor=INK, leftIndent=16, bulletIndent=4, spaceAfter=4)
linum   = S("linum", fontName="Helvetica", fontSize=11.5, leading=16.5, textColor=INK, leftIndent=20, bulletIndent=2, spaceAfter=7)
note    = S("note", fontName="Helvetica-Oblique", fontSize=10, leading=14, textColor=MUTED, spaceAfter=5)
petition= S("petition", fontName="Times-Roman", fontSize=14, leading=21, textColor=INK, alignment=TA_LEFT, spaceAfter=8)
petben  = S("petben", fontName="Times-Bold", fontSize=14.5, leading=21, textColor=OXBLOOD)
boxh    = S("boxh", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=INDIGO, spaceAfter=4)
cell    = S("cell", fontName="Helvetica", fontSize=10.5, leading=13.5, textColor=INK)
cellb   = S("cellb", fontName="Helvetica-Bold", fontSize=10.5, leading=13.5, textColor=INK)
cellbhl = S("cellbhl", fontName="Helvetica-Bold", fontSize=10.5, leading=13.5, textColor=INDIGO)

story = []

def rule(c=COPPER, w=1.4, sp=8):
    story.append(Spacer(1, sp))
    story.append(HRFlowable(width="100%", thickness=w, color=c, spaceBefore=0, spaceAfter=0))
    story.append(Spacer(1, sp))

def bullets(items, style=li, bullet="•"):
    for it in items:
        story.append(Paragraph(it, style, bulletText=bullet))

def steps(items):
    for n, it in enumerate(items, 1):
        story.append(Paragraph(it, linum, bulletText=f"{n}."))

def callout(flows, bg=CREAM, border=COPPER_L, pad=10):
    t = Table([[flows]], colWidths=[doc.width])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1), bg),
        ("BOX",(0,0),(-1,-1), 1, border),
        ("LEFTPADDING",(0,0),(-1,-1), pad+2),
        ("RIGHTPADDING",(0,0),(-1,-1), pad+2),
        ("TOPPADDING",(0,0),(-1,-1), pad),
        ("BOTTOMPADDING",(0,0),(-1,-1), pad),
    ]))
    story.append(t)

# ---------------- MASTHEAD ----------------
story.append(Paragraph("MONEY WORKING &middot; BELTANE BOOST", eyebrow))
story.append(Paragraph("Run of Show", title))
story.append(Paragraph("Sunday, October 18, 2026 &middot; Atlanta, GA &middot; drawing / increase", subtitle))
rule(COPPER, 2, 7)

# ---------------- VERDICT / TIMING ----------------
verdict = []
verdict.append(Paragraph("DO IT TODAY &mdash; the window is clean.", boxh))
verdict.append(Paragraph(
    "Sunday is the Sun&rsquo;s day (success, gold, prosperity). The <b>First Quarter moon goes exact at 12:13 PM EDT</b> "
    "&mdash; the decisive-push gate of the waxing cycle, the point you commit the momentum. The planetary hours fall so that "
    "<b>Saturn</b> (clearing/banishing) holds the cleanse window and <b>Jupiter</b> (wealth/expansion) opens for the charge "
    "right on the heels of the First Quarter.", cell))
callout(verdict, bg=GOLDHL, border=COPPER)
story.append(Spacer(1,10))

story.append(Paragraph("Your two windows today", h3))
win = [
    ["", "WINDOW", "RULES", "DO"],
    ["★", "11:30 AM &ndash; 12:26 PM", "Saturn hour", "CLEANSE (clear + re-tune)"],
    ["◦", "12:13 PM (exact)", "First Quarter moon", "the seam &mdash; clears the way"],
    ["★", "12:26 PM &ndash; 1:23 PM", "Jupiter hour", "CHARGE (light + petition)"],
    ["", "2:19 &ndash; 3:15 PM", "Sun hour", "backup charge window"],
    ["", "3:15 &ndash; 4:11 PM", "Venus hour", "backup charge window"],
]
wrows = [[Paragraph(c, cell if i>0 else cellbhl) for c in r] for i,r in enumerate(win)]
wt = Table(wrows, colWidths=[0.3*inch, 1.9*inch, 1.5*inch, 2.4*inch])
wt.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0), INDIGO),
    ("TEXTCOLOR",(0,0),(-1,0), colors.white),
    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
    ("FONTSIZE",(0,0),(-1,0),9.5),
    ("BACKGROUND",(0,1),(-1,1), GREENHL),
    ("BACKGROUND",(0,3),(-1,3), GOLDHL),
    ("LINEBELOW",(0,0),(-1,-1), 0.4, LINE),
    ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("TOPPADDING",(0,0),(-1,-1),5),
    ("BOTTOMPADDING",(0,0),(-1,-1),5),
    ("LEFTPADDING",(0,0),(-1,-1),6),
]))
story.append(wt)
story.append(Spacer(1,5))
story.append(Paragraph("Plan: prep now &rarr; <b>cleanse 11:30&ndash;12:26</b> &rarr; <b>charge 12:26&ndash;1:23</b>, with the First Quarter firing at 12:13 in the seam. If you miss it, use the Sun or Venus backup window &mdash; still today.", note))

# full planetary hours (reference)
story.append(Paragraph("Full planetary hours &mdash; today (reference)", h3))
story.append(Paragraph("Sunrise ~7:45 AM, sunset ~7:00 PM (Atlanta). Daylight 11h15m &divide; 12 = ~56 min per hour. Sunday starts on the Sun; Chaldean order follows.", note))
ph = [
    ["Sun 7:45&ndash;8:41a", "Venus 8:41&ndash;9:38a", "Merc 9:38&ndash;10:34a"],
    ["Moon 10:34&ndash;11:30a", "<b>Saturn 11:30a&ndash;12:26p</b>", "<b>Jupiter 12:26&ndash;1:23p</b>"],
    ["Mars 1:23&ndash;2:19p", "Sun 2:19&ndash;3:15p", "Venus 3:15&ndash;4:11p"],
    ["Merc 4:11&ndash;5:08p", "Moon 5:08&ndash;6:04p", "Saturn 6:04&ndash;7:00p"],
]
phrows = [[Paragraph(c, cell) for c in r] for r in ph]
pht = Table(phrows, colWidths=[doc.width/3.0]*3)
pht.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4, LINE),
    ("BACKGROUND",(1,1),(1,1), GREENHL),
    ("BACKGROUND",(2,1),(2,1), GOLDHL),
    ("TOPPADDING",(0,0),(-1,-1),4),
    ("BOTTOMPADDING",(0,0),(-1,-1),4),
    ("LEFTPADDING",(0,0),(-1,-1),5),
]))
story.append(pht)

rule()

# ---------------- THE NUMBERS ----------------
story.append(Paragraph("The numbers holding today", h2))
bullets([
    "<b>Personal Day 11/2</b> &mdash; your Life Path doubled. Your channel is at full gain today.",
    "<b>Universal Day 20 &mdash; Judgement.</b> The trumpet: the call answered, the thing summoned arriving.",
    "<b>Personal Year 1</b> (the Magician, founding) inside your <b>8 Pinnacle</b> (2026&ndash;2034, material mastery) &mdash; the first year of your eight-year money window.",
    "<b>$150,000</b> &rarr; 1+5 = <b>6</b> &mdash; The Lovers, <i>and your Birthday number</i>: the provider who holds the people. <b>$300,000</b> &rarr; <b>3</b> &mdash; The Empress, abundance made visible.",
])

rule()

# ---------------- PREP / CLEANSE ----------------
story.append(Paragraph("PART I &mdash; Preparation &amp; Cleansing", h2))
story.append(Paragraph("Saturn hour, 11:30 AM &ndash; 12:26 PM. Saturn rules clearing and removing &mdash; this is the hour to strip the field before you draw.", note))

story.append(Paragraph("A. Ready the space (do first)", h3))
bullets([
    "Leave the <b>cinnamon, salt, clove, and lime seeds</b> right where they are &mdash; that is active money-and-protection materia (cinnamon &amp; clove draw, salt guards, lime seeds clear the path &amp; plant increase), <b>not</b> grime. Clear only truly spent debris &mdash; dead matches, trash &mdash; carefully <i>around</i> it. The materia stays.",
    "Do <b>not</b> disturb the sealed Beltane pieces &mdash; the petition under the white candle, the wax-and-dirt in the glass-and-copper. Clear <i>around</i> them.",
    "Set a fresh glass of cool water on the altar as an offering. Crack a window so the stale current has somewhere to go.",
    "Lay out: singing bowl + striker, beeswax candle, green candle, dressing oil, Palo Santo, Florida water (if you have it), the pad + pen, lighter, your Bible.",
])

story.append(Paragraph("B. Cleanse yourself (the operator)", h3))
bullets([
    "Wash hands and face with cool water &mdash; or a full spiritual bath if you have time. Florida water on the back of the neck, wrists, crown if you have it.",
    "Light Palo Santo. Move the smoke over yourself <b>crown to feet</b>, sweeping downward and off &mdash; you are taking the stale frequency off the antenna.",
])

story.append(Paragraph("C. Cleanse the space + reclaim the fuel", h3))
bullets([
    "Strike the singing bowl and carry it (or its ring) around the room and over the altar &mdash; let the tone clear and re-tune the field. Palo Santo the four corners and the altar, sweeping the current toward the door and out.",
    "On the porn near the altar: this is not about shame &mdash; it&rsquo;s about <b>fuel</b>. Your sexual force is your most concentrated creative/manifesting charge; porn siphons it into a loop that births nothing. Don&rsquo;t just clear it &mdash; <b>reclaim it</b> and point it at the working.",
])
reclaim = [Paragraph("Spoken reclaim (your words, or these):", boxh),
           Paragraph("&ldquo;I call my own creative force back to me &mdash; every drop I spent and scattered. "
                     "It is mine, and I turn it now toward this working and toward my life. "
                     "This altar is clean, and I keep it clean.&rdquo;", petition)]
callout(reclaim)

rule()

# ---------------- THE WORKING ----------------
story.append(Paragraph("PART II &mdash; The Working", h2))
story.append(Paragraph("Jupiter hour, 12:26 PM &ndash; 1:23 PM (the great benefic of wealth). Bowl-open to bowl-seal.", note))

story.append(Paragraph("Dress the candles first", h3))
bullets([
    "Dress both the beeswax and the green candle with oil, pulling the oil <b>inward / toward you</b> (base toward the wick-side) &mdash; that is <i>drawing</i>, not sending away.",
    "If you want the tighter cord: carve your name, or <b>150,000</b>, into the green candle before dressing.",
    "Beeswax = the pure amplifier (abundance, the hive, sun-gold). Green = the aim (money, increase). Burn them together.",
])

story.append(Paragraph("The run", h3))
steps([
    "<b>Open.</b> Center, three slow breaths. Strike the bowl once and let it ring all the way out &mdash; the space comes to attention.",
    "<b>Invoke.</b> &ldquo;In the name of the Father, the Son, and the Holy Spirit &mdash; the Source behind these words.&rdquo; Greet the Monad and your people.",
    "<b>Light.</b> Read <b>Psalm 23</b> as you light the beeswax, then the green (your provision anchor &mdash; &lsquo;I shall not want&rsquo;). Name aloud what the candles are for: money drawn to you, by right, harming none.",
    "<b>Petition.</b> Read your petition (next page) aloud, present-tense, in gratitude. Lay it with the Beltane petition &mdash; not under the sealed one.",
    "<b>Charge.</b> Read <b>Psalm 112</b> over the flames (the dispersing-wealth psalm). Hold your hands over the altar (not too close), and pour the reclaimed force in. Feel the relaxed <i>knowing</i> &mdash; the palms, the closeness. You are not reaching; you are confirming it&rsquo;s arriving.",
    "<b>Thank.</b> Speak gratitude to the Monad. This is where the gratitude paper belongs &mdash; parchment, under the red cactus.",
    "<b>Seal.</b> Strike the bowl once to close and set the work.",
])

rule()

# ---------------- PETITION ----------------
story.append(Paragraph("The Petition &mdash; copy this in your own hand", h2))
pet = []
pet.append(Paragraph("In the name of the Father, the Son, and the Holy Spirit &mdash; the Source behind these words &mdash; I give thanks.", petition))
pet.append(Paragraph("Thank you for the money that is already mine and already flowing to me. "
                     "Thank you that <b>$150,000 or more comes to me this year, and $300,000 or more comes to me in every year after</b> "
                     "&mdash; by right and natural means, harming none.", petition))
pet.append(Paragraph("I receive it with an open hand: to free me from selling my hours, and to hold and help everyone I am here to serve. "
                     "It is already done. I am grateful. And so it is.", petition))
pet.append(Spacer(1,4))
pet.append(Paragraph("_______________________________", cell))
pet.append(Paragraph("your name &mdash; and, if you speak it, &lsquo;born of [your mother]&rsquo; beneath", note))
callout(pet, bg=CREAM, border=COPPER)

story.append(Spacer(1,8))
story.append(Paragraph("The Psalms", h3))
bullets([
    "<b>Psalm 23</b> &mdash; read as you light (provision: &lsquo;I shall not want&rsquo;).",
    "<b>Psalm 112</b> &mdash; read as you charge. The money psalm of giving: &lsquo;Wealth and riches shall be in his house&hellip; he hath dispersed, he hath given to the poor.&rsquo; (v.3, v.9)",
])
story.append(Paragraph("Read both from your own altar Bible &mdash; speak the words off the page, not off a screen.", note))

rule()

# ---------------- AFTER ----------------
story.append(Paragraph("PART III &mdash; After", h2))
bullets([
    "<b>Snuff or pinch</b> the candles &mdash; don&rsquo;t blow them out (blowing scatters the work). Or let them burn safely if you can watch them.",
    "Keep your <b>daily burn</b> going (~28 min) as you have been &mdash; this was a <i>boost</i>, not a replacement.",
    "Leave the new petition in place. Leave the sealed Beltane pieces untouched.",
    "<b>Boots on the ground.</b> The working consummates in action. Tend the two irons you&rsquo;ve already got in the fire &mdash; answer the calls, send the thing, take the meeting. The road opens; you still walk it.",
    "Watch for the signs. You said it&rsquo;s close. Move like it is.",
])

rule(COPPER, 1.4, 8)

# ---------------- HONEST NOTES ----------------
story.append(Paragraph("Honest notes", h3))
bullets([
    "<b>Time checked live today:</b> current time, First Quarter (12:13 PM EDT exact), and sunrise/sunset were pulled from sources this session. Sunrise/sunset vary ~1 min between sources, so the hour boundaries are &plusmn;~2 min &mdash; don&rsquo;t stress the exact second; work the window.",
    "<b>Planetary hours</b> are the traditional Hermetic/Hoodoo timing method (daylight &divide; 12, Chaldean order, day-ruler first). Math shown above.",
    "<b>The Psalm verses</b> are from the KJV as I carry them &mdash; eye-check them against your altar Bible before you speak them.",
    "This is <b>your</b> working. If anything here reads off to your channel, that&rsquo;s the signal &mdash; tell me and we correct before you light anything.",
], style=S("lin2", fontName="Helvetica", fontSize=10, leading=14, textColor=MUTED, leftIndent=16, bulletIndent=4, spaceAfter=5))

doc.build(story)
print("WROTE:", OUT)
