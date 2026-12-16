#!/usr/bin/env python3
"""Builds the main soberelf.com pages from the Site Blueprint (Nov 13, 2026).

Run: python3 make_site.py
Writes: index.html, counselors/, booklet/, studio/, about/
Does NOT touch /day/ (QR pages, see DAY-PAGES.md) or /dave/ (hand-edited).
No analytics, trackers, cookies or outside fonts. Keep it that way.
"""
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "dave@soberelf.com"
PHONE = "715-622-0011"
PHONE_TEL = "+17156220011"

NAV = [("/day/", "Clean For Today"), ("/booklet/", "Free PDF"), ("/counselors/", "For Treatment Centers"),
       ("/studio/", "Studio"), ("/about/", "About")]


import hashlib as _h
CSS_V=_h.md5(open(__import__("os").path.join(__import__("os").path.dirname(__file__),"assets/site.css"),"rb").read()).hexdigest()[:8]

def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/dm-serif-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
<title>{title}</title>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def top(current):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="top"><div class="wrap">
<a class="logo" href="/"><img src="/sober-elf-typeface.png" alt="sober elf, home" width="230" height="46"></a>
<nav aria-label="Main">{links}</nav>
</div></header>
<main id="main">
"""


FOOT = f"""</main>
<footer><div class="wrap">
<p class="help"><strong>If a feeling includes wanting to die or hurt yourself, that is an emergency.</strong> Tell someone now, or call or text <a href="tel:988">988</a>.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="/day/">Clean For Today: all 28 days</a></p>
<p class="social"><a href="https://www.youtube.com/@SoberElf" target="_blank" rel="noopener" aria-label="Sober Elf Studio on YouTube" title="YouTube"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a><a href="https://www.tiktok.com/@soberelfstudio" target="_blank" rel="noopener" aria-label="Sober Elf Studio on TikTok" title="TikTok"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a><a href="https://www.instagram.com/sober.elf/" target="_blank" rel="noopener" aria-label="Sober Elf Studio on Instagram" title="Instagram"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg></a></p>
<p class="fine">Clean For Today is an independent project of Sober Elf Studio LLC. It is not affiliated with or endorsed by any twelve-step fellowship or treatment facility. It is not medical advice or a substitute for your care team.</p>
<p class="fine">© 2026 Sober Elf Studio LLC · soberelf.com</p>
</div></footer>
</body>
</html>
"""


def page(path, current, title, desc, body):
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, desc) + top(current) + body + FOOT, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


HOME = """<section class="hero"><div class="wrap">
<p class="label">Clean For Today: Your First 28 Days</p>
<h1>Every day is read by someone who has been in treatment for addiction.</h1>
<p class="lead">28 short readings for your first days clean. We keep the readers' names private. You can still hear them.</p>
<div class="listen">
<p class="t">Day 1: Gloves Down</p>
<p class="s">About a minute.</p>
<audio controls preload="none" src="/audio/day01.mp3"></audio>
</div>
<div class="btns"><a class="btn main" href="/day/1/">Start at Day 1</a><a class="btn alt" href="/day/">See all 28 days</a></div>
</div></section>

<section><div class="wrap">
<p class="label">Why their voices</p>
<p class="voices">Counselors, nurses, doctors and judges want you to make it. But on your second night in treatment, it feels like no one cares. Like nobody understands what you're going through. The people who read these days have been where you are.</p>
<p class="quote">"I've sat in that chair six times. The first five times, I thought I was the exception. Three of those times, I walked out before it was over."</p>
<p class="sig">Dave B.</p>
</div></section>

<section><div class="wrap">
<p class="label">How it works</p>
<h2>One day at a time. Start anywhere.</h2>
<ul class="plain">
<li>Hear the day, then read it. About two minutes.</li>
<li>Each day stands alone. Skip ahead, go back, take the rest home.</li>
<li>The pocket booklet works without a phone or a screen. Its <em>Before You Walk Out</em> page is for the night you want to leave.</li>
</ul>
<div class="btns"><a class="btn alt" href="/booklet/">Get the free PDF</a></div>
</div></section>

<section><div class="wrap">
<p class="label">Counselors, nurses and staff</p>
<p>Read it before your patients do, and tell us what to change. If the answer is no, or not yet, I still want your notes.</p>
<p>The <strong><em>Before You Walk Out</em></strong> section is physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT).</p>
<div class="btns"><a class="btn alt" href="/counselors/">For Treatment Centers</a></div>
</div></section>

<section><div class="wrap">
<a class="more" href="/studio/">
<p class="label" style="margin:0">More from Sober Elf Studio</p>
<h2 style="margin:0">Dave's Story, the documentary and our studio work</h2>
<p class="muted" style="margin:0">An animated series scored by Aaron Scharmer, a 2027 film on addiction and the brain, and video, animation and design for mission-driven clients.</p>
<span class="go">Go to Studio &rarr;</span>
</a>
</div></section>
"""

COUNSELORS = f"""<section class="hero"><div class="wrap">
<p class="label">For treatment centers</p>
<h1>Help them stay. Keep them alive if they don't.</h1>
<p class="lead"><em>Clean For Today</em> is a peer support booklet for your patients' first 28 days: one short reflection a day, written and read by people who have been through treatment for addiction. Our mission is to keep patients from leaving before they finish the program, and to keep them alive if they don't.</p>
<p class="lead">The <strong><em>Before You Walk Out</em></strong> section is physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT).</p>
<div class="btns"><a class="btn main" href="#request">Request a proof</a><a class="btn alt" href="/counselors/CFT_Program_Director_OnePager.pdf" download>Download the one-pager</a></div>
</div></section>

<section><div class="wrap">
<p class="label">What it is</p>
<div class="grid">
<div class="card"><div class="body"><h3>Peer support on paper</h3><p>28 one-page reflections, about two minutes each. No phone or screen needed. Written by someone who has been through inpatient treatment six times, and walked out of three.</p></div></div>
<div class="card"><div class="body"><h3>Before You Walk Out</h3><p>For the patient with the bag half packed. Physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT). It covers lower tolerance, fentanyl, naloxone, Never Use Alone, and your readmission number.</p></div></div>
<div class="card"><div class="body"><h3>Heard, not just read</h3><p>Every day has a QR code that opens a recording of that day, read aloud by someone who has been in treatment for addiction. Their names stay private.</p></div></div>
</div>
</div></section>

<section><div class="wrap">
<p class="label">Privacy</p>
<ul class="plain"><li>No tracking. No analytics, no cookies, no sign-up.</li><li>The QR codes open a plain page on soberelf.com, and the audio plays from that page.</li><li>We never collect anything about who is in treatment.</li></ul>
</div></section>

<section><div class="wrap">
<p class="label">Look inside</p>
<h2>Four pages from the booklet</h2>
<div class="grid">
<figure class="card page" style="margin:0"><img src="/img/look/walkout.jpg" alt="Booklet page, Before You Walk Out" loading="lazy"><figcaption class="body"><p><em>Before You Walk Out</em>: physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT). For the patient with the bag half packed.</p></figcaption></figure>
<figure class="card page" style="margin:0"><img src="/img/look/day1.jpg" alt="Booklet page, Day 1: Gloves Down" loading="lazy"><figcaption class="body"><p>Day 1: where every stay starts.</p></figcaption></figure>
<figure class="card page" style="margin:0"><img src="/img/look/day4.jpg" alt="Booklet page, Day 4: The Longest Hallway" loading="lazy"><figcaption class="body"><p>Day 4: sends the reader to the nurses' station.</p></figcaption></figure>
<figure class="card page" style="margin:0"><img src="/img/look/day24.jpg" alt="Booklet page, Day 24: The Plan" loading="lazy"><figcaption class="body"><p>Day 24: the reader writes a plan for the first days after discharge and goes over it with their counselor.</p></figcaption></figure>
</div>
</div></section>

<section><div class="wrap">
<p class="label">How it works on the unit</p>
<p>One page a day, about two minutes to read, no phone needed. The days can stand alone, so a reader can start anywhere, skip ahead, or take the rest home.</p>
<p class="label" style="margin-top:28px">Where it stands</p>
<p>The <em>Before You Walk Out</em> section is physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT). The rest of the booklet comes to your counselors first, because they know the unit.</p>
<p class="quote">"I'll make every change you ask for. If you'd cut a page, it's cut."</p>
</div></section>

<section><div class="wrap">
<p class="label">How a pilot works</p>
<p class="quote">"Nothing happens without your OK, and you can stop it at any step."</p>
<ol class="steps">
<li>"Your counselors review the proof, on whatever timeline works for them."</li>
<li>"I make the changes and bring back a clean copy."</li>
<li>"The center gives written permission, from whoever needs to approve it. A short letter is enough, and it protects everyone."</li>
<li>"I send a print-ready file with your readmission number on the walk-out page. Your center prints as many copies as it wants."</li>
<li>"Staff hand them out to whoever they think it would help."</li>
<li>"Feedback stays anonymous. A short card goes in each booklet, and patients hand it to their counselor. There are no fields for names, dates or initials."</li>
<li>"We talk afterward and decide together whether to keep going, change it, or stop."</li>
</ol>
</div></section>

<section><div class="wrap">
<p class="label">For your program director</p>
<p>A one-page summary to hand to whoever approves patient materials.</p>
<div class="btns"><a class="btn alt" href="/counselors/CFT_Program_Director_OnePager.pdf" download>Download the one-pager</a></div>
</div></section>

<section><div class="wrap two">
<div><p class="label">What I'm asking</p>
<ul class="plain"><li>Read the proof and mark it up.</li><li>Tell us honestly if it's worth trying with a few patients.</li><li>Point us to whoever would approve a small pilot.</li></ul></div>
<div><p class="label">What I'm not asking for</p>
<ul class="plain"><li>Money for a pilot.</li><li>An endorsement of me, the booklet, or any fellowship.</li><li>Patient names, stories, photos, or any information about who is in treatment.</li><li>Permission to use the center's name, unless the center gives it in writing.</li></ul></div>
</div></section>

<section id="request"><div class="wrap">
<p class="label">Request a proof</p>
<h2>If the answer is no, or not yet, I still want your notes.</h2>
<form class="box" action="mailto:{EMAIL}?subject=Clean%20For%20Today%20request" method="post" enctype="text/plain">
<label>Name<input name="Name" autocomplete="name" required></label>
<label>Role<input name="Role" placeholder="AODA counselor, program director"></label>
<label>Email or phone<input name="Contact" required></label>
<label>What would help?<select name="Request"><option>Send me a proof</option><option>Talk about a pilot</option><option>Just the free PDF</option></select></label>
<p class="note">Please don't include anything about patients.</p>
<button class="btn main" type="submit">Send</button>
<p class="note">Sending opens your email app with this message filled in. Or write to <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</form>
</div></section>
"""

BOOKLET = """<section class="hero"><div class="wrap">
<p class="label">Free PDF</p>
<h1>The whole booklet, free to download.</h1>
<p class="lead">Clean For Today: Your First 28 Days. All 28 pages, free for anyone in recovery who wants a copy for themselves.</p>
<div class="btns"><a class="btn main" href="/booklet/CFT_Booklet_28_Days_r29.pdf" download>Download the free PDF</a></div>
<p class="note" style="margin-top:12px">PDF, about 9 MB</p>
</div></section>

<section><div class="wrap">
<p class="label">Running a facility?</p>
<p>For printed packs, or a version with your readmission number on the back, see <a href="/counselors/">For Treatment Centers</a>.</p>
</div></section>

<section><div class="wrap">
<p class="label">Listen along</p>
<p>Every day has its own page at soberelf.com/day, where you can hear it read by someone who has been in treatment for addiction.</p>
<div class="btns"><a class="btn alt" href="/day/">See all 28 days</a></div>
</div></section>

<section><div class="wrap">
<p class="label">Rights</p>
<p>Free to download for your own use. © 2026 Sober Elf Studio LLC. All rights reserved.</p>
</div></section>
"""

STUDIO = f"""<section class="hero"><div class="wrap">
<p class="label">Studio</p>
<h1>Dave's Story, the documentary and our studio work.</h1>
<p class="lead">The studio behind Clean For Today. Now taking on work for recovery organizations, treatment programs and independent artists.</p>
<div class="btns"><a class="btn main" href="/dave/">Watch Dave's Story</a><a class="btn alt" href="#start">Start a project</a></div>
</div></section>

<section><div class="wrap">
<p class="label">Dave's Story</p>
<p>An animated series about addiction and recovery, with an original score by Aaron Scharmer. Six episodes are out.</p>
<div class="btns"><a class="btn alt" href="/dave/">Watch the episodes</a></div>
</div></section>

<section><div class="wrap">
<p class="label">Coming 2027</p>
<p>A one-hour documentary on addiction and the brain, weaving its biology with the spiritual healing of 12-step recovery.</p>
</div></section>

<section><div class="wrap">
<p class="label">What we make</p>
<p>Video editing (Adobe Premiere Pro), motion graphics, character animation, websites, logos and graphics.</p>
</div></section>

<section><div class="wrap">
<p class="label">Work</p>
<div class="grid">
<a class="card" href="/dave/"><img src="/img/dave/daves_story_ep01_thumb.jpg" alt="Dave's Story, Episode 1" loading="lazy"><div class="body"><h3>Dave's Story</h3><p>Animated series, 6 episodes out, original score by Aaron Scharmer.</p></div></a>
<a class="card" href="/day/"><img src="/img/cft-card.jpg" alt="Clean For Today booklet cover" loading="lazy"><div class="body"><h3>Clean For Today</h3><p>28 daily readings, each spoken by someone who has been in treatment for addiction.</p></div></a>
<div class="card"><div class="photo" style="border:0;border-radius:0">Aaron Scharmer Music</div><div class="body"><h3>Aaron Scharmer Music</h3><p>Website and logo, in progress.</p></div></div>
</div>
</div></section>

<section id="start"><div class="wrap">
<p class="label">Start a project</p>
<h2>What do you need?</h2>
<form class="box" action="mailto:{EMAIL}?subject=Studio%20project" method="post" enctype="text/plain">
<label>Name<input name="Name" autocomplete="name" required></label>
<label>Email<input name="Email" type="email" autocomplete="email" required></label>
<label>Organization<input name="Organization" autocomplete="organization"></label>
<label>What do you need?<textarea name="Project"></textarea></label>
<button class="btn main" type="submit">Send</button>
<p class="note">Sending opens your email app with this message filled in. Or write to <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</form>
</div></section>
"""

ABOUT = """<section class="hero"><div class="wrap two" style="align-items:center">
<div><p class="label">About</p>
<h1>"I've sat where you're sitting. Six times."</h1>
<p class="sig">Dave B.</p></div>
<img src="/img/dave/daves_story_ep02_thumb.jpg" alt="Dave's Story animation still" style="width:100%;border-radius:6px;border:1px solid rgba(138,101,69,.35)">
</div></section>

<section><div class="wrap">
<p class="quote">"It took me six inpatient rehabs, two overdoses that almost killed me, and a prison sentence. The first five times, I thought I was the exception. Three of those times, I walked out before it was over. My addiction had a story for every occasion, and I believed every one. The sixth time, I came in from a tent along the highway in Oregon. I'd lost custody of my son, my marriage, my career, and every dollar I'd ever made. The rehab didn't change the sixth time. I did. I stopped doing it my way, and I let people help me."</p>
<p class="note">From the foreword to Clean For Today</p>
</div></section>

<section><div class="wrap">
<p class="label">Why I made this</p>
<p class="quote">"What I needed in those first nights was something short, plain and honest, from someone who had been there, to read when the unit went quiet and my head got loud."</p>
<p>The long version is Dave's Story.</p>
<div class="btns"><a class="btn alt" href="/dave/">Watch Dave's Story</a></div>
</div></section>

<section><div class="wrap two">
<div><p class="label">Who makes it</p>
<p><strong>Dave B.</strong>, Director. Writing, voice, editing, animation, VFX and production.</p>
<p><strong>Aaron Scharmer</strong>, Composer. Scores Dave's Story and Clean For Today.</p></div>
<div><p class="label">What we stand for</p>
<dl class="values"><dt>Honest</dt><dd>We tell the truth about addiction, about ourselves, and about what the work has and hasn't earned.</dd>
<dt>Open-minded</dt><dd>We take the hard notes, from counselors, critics and newcomers, and change the work.</dd>
<dt>Willing</dt><dd>We do the next right thing before we feel ready.</dd></dl></div>
</div></section>

<section><div class="wrap">
<p class="label">What we don't do</p>
<ul class="plain"><li>We don't speak for, or claim affiliation with, any twelve-step fellowship.</li><li>We don't give medical advice or replace a patient's care team.</li><li>We don't collect information on anyone in treatment.</li><li>We don't use a facility's name without its written permission.</li></ul>
<div class="btns"><a class="btn main" href="/counselors/">For Treatment Centers</a></div>
</div></section>
"""

EPISODES = [  # (number, title, length, YouTube id, thumbnail)
    (1, "The Exception", "0:43", "WsrGWYxnHoQ", "/img/dave/daves_story_ep01_thumb.jpg"),
    (2, "The Golden Boy", "2:16", "rWHAB5nlIWU", "/img/dave/daves_story_ep02_thumb.jpg"),
    (3, "The Career", "1:52", "mSqkOI--yGs", "/img/dave/daves_story_ep03_thumb.jpg"),
    (4, "The Message", "1:55", "JuuJgM8pEZA", "/img/dave/daves_story_ep04_thumb.jpg"),
    (5, "The Clean Time", "2:13", "SBGQN-KArFY", "/img/dave/daves_story_ep05_thumb.jpg"),
    (6, "The Surrender", "1:49", "J_bvW1GHLVU", "/img/dave/daves_story_ep06_thumb.jpg"),
]


def dave_body():
    def card(n, t, ln, vid, img):
        pic = (f'<img src="{img}" alt="" loading="lazy">' if img else
               f'<span class="photo" style="border:0;border-radius:0;font-family:DM Serif Display,Georgia,serif;font-size:1.6rem">Episode {n}</span>')
        name = f"Episode {n}: {t}" if t else f"Episode {n}"
        meta = f"{ln} · Original series" if ln else "Original series"
        return (f'<button class="card ep" type="button" data-id="{vid}" style="padding:0;text-align:left;font:inherit;cursor:pointer;width:100%">'
                f'{pic}<span class="body" style="display:block"><h3>{name}</h3><p>{meta}</p></span></button>')
    cards = "".join(card(*e) for e in EPISODES)
    return f"""<section class="hero"><div class="wrap">
<p class="label">An original animated series</p>
<h1>Dave's Story</h1>
<p class="lead">He was born to be exceptional. His addiction had other plans. A story of addiction and recovery, in his own words.</p>
</div></section>

<section><div class="wrap">
<p class="label">Episodes</p>
<div class="grid">{cards}</div>
<p class="muted" style="margin-top:22px">Original music by Aaron Scharmer.</p>
<div class="btns"><a class="btn alt" style="display:inline-flex;align-items:center;gap:8px" href="https://youtube.com/@SoberElf?sub_confirmation=1" target="_blank" rel="noopener"><svg class="yt" viewBox="0 0 28 20" width="24" height="17" aria-hidden="true" focusable="false"><rect width="28" height="20" rx="5" fill="#FF0000"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>Subscribe on YouTube</a></div>
</div></section>

<dialog id="player" style="width:min(860px,94vw);padding:0;border:1px solid var(--oak);background:var(--deep)">
<form method="dialog" style="display:flex;justify-content:flex-end"><button class="btn alt" style="min-height:44px;border:0">Close</button></form>
<div style="position:relative;padding-top:56.25%"><iframe id="frame" title="Dave's Story episode" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="autoplay; encrypted-media" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
</dialog>
<script>
const d=document.getElementById('player'),f=document.getElementById('frame');
document.querySelectorAll('.ep').forEach(b=>b.addEventListener('click',()=>{{f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1';d.showModal();}}));
d.addEventListener('close',()=>{{f.src='';}});
</script>
"""


if __name__ == "__main__":
    page("dave/index.html", "/dave/", "Dave's Story · Sober Elf Studio",
         "Dave's Story, an animated series about addiction and recovery.", dave_body())
    page("index.html", "/", "Sober Elf Studio · Clean For Today",
         "Clean For Today: a pocket booklet of 28 one-page reflections for people in inpatient treatment, from Sober Elf Studio.", HOME)
    page("counselors/index.html", "/counselors/", "For Treatment Centers · Sober Elf Studio",
         "Clean For Today: a peer support booklet for your patients' first 28 days. The Before You Walk Out section is physician reviewed and approved by a Wisconsin substance abuse counselor (SAC-IT).", COUNSELORS)
    page("booklet/index.html", "/booklet/", "Free PDF · Clean For Today",
         "Download Clean For Today: Your First 28 Days, free for your own use.", BOOKLET)
    page("studio/index.html", "/studio/", "Studio · Sober Elf Studio",
         "Video editing, motion graphics, character animation, websites, logos and graphics.", STUDIO)
    page("about/index.html", "/about/", "About · Sober Elf Studio",
         "Dave B. and the people behind Clean For Today and Dave's Story.", ABOUT)
