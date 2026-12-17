#!/usr/bin/env python3
"""Builds soberelf.com/day/1 ... /day/28 for GitHub Pages.  make_days.py v3.0
Copyright Sober Elf Studio LLC

Run:  python3 make_days.py   (rewrites the day/ folder)

- Every day page shows that day's reflection (CFT: Online r23), written out.
- A day whose recording is in audio/dayNN.mp3 gets a player. Otherwise it says
  the recording is coming soon.
- Recordings are our own files, served from this site. MP3s carry no names and no
  tags (ffmpeg -map_metadata -1). Reader names never appear anywhere on these pages.
- No analytics, no trackers, no outside fonts or scripts: nothing on these
  pages can identify who scanned a QR code.
"""
import html, os, re
from make_site import head, top, FOOT as SITE_FOOT

PLAYLIST = ""   # paste the "Clean For Today — Days 1–28" playlist link here when it exists

# (title, YouTube video ID). The recording comes from audio/dayNN.mp3. A video ID adds a plain
# "Watch Day N on YouTube" link (no embed: nothing loads from YouTube unless the visitor taps it).
VIDEOS = [
    ("Gloves Down", "50T1cMT4Slg"),
    ("Forever Is Too Heavy", "dRjMNt2xuGM"),
    ("The Chair", "lFYLUyLoljw"),
    ("The Heaviest Phone", "L32ePaFK5FM"),
    ("Clean Isn't Numb", "0_kRUkbFuno"),
    ("Small Things", "NMW1j61EauQ"),
    ("Still Here", "F_atkl7998M"),
    ("Wreckage", "9Hkk0b90Bt4"),
    ("Hope", "l5wRfCxRW9Y"),
    ("Letting Go", "__wftSWBT6Y"),
    ("Just One", "8Qj5PhXlB-Y"),
    ("It Passes", "1dN3qSDFPvw"),
    ("Open Mind", "yALCsgNuCOg"),
    ("Willing", "ZFL3VyJJlS0"),
    ("Halt", "BLBL889QHkI"),
    ("The Tape", "TNCuN3l_pGw"),
    ("Fear", "qjUUB7iP8aA"),
    ("The Coffee", "o6HArGNawNM"),
    ("Alone", "O3MMH1QAlmQ"),
    ("Old Roads", "QRc9vUpJ1zE"),
    ("Progress", "f_y2RqlW8jo"),
    ("Shame", "EhXU6QHe9jo"),
    ("The Mirror", "qj6gDp5CW2o"),
    ("The Plan", "x92tOe1VyOI"),
    ("Earning It Back", "_R0MOdbbElg"),
    ("Saturday Night", "TgxTNZvOYvU"),
    ("Grateful Anyway", "PEz_h1spy4A"),
    ("Pass It On", "C9yz1QIQCA0"),
]

# Each day's reflection (CFT: Online r23, 2026-11-25): the text of record, matched to what each
# reader says in the video. Each string is one paragraph. <i>...</i> marks italics.
SCRIPTS = [
    ["Nobody walks into recovery proud. We get here beaten. Out of tricks. Out of excuses. Out of people who still believe what we say.", "But here's the good news: admitting we're powerless over our addiction isn't losing the fight. It's finally seeing the fight was rigged. For years we were swinging at something that never got tired, never slept, never missed a chance. Today we get to put the gloves down.", "We don't have to win. We just have to quit lying about who's been winning. That honesty feels like defeat at first. It isn't. It's the first solid ground we've stood on in a long time. Today, we tell the truth about it. And we stay clean while we do."],
    ["The disease loves big numbers. <i>Never again. The rest of your life. Forever.</i> It hands us forever, like a weight we were never built to lift, then laughs when we drop it.", "We don't carry <i>forever</i>. We carry <i>today</i>. Today has edges. It has a morning and a night and a pillow at the end. We can stay clean from here to that pillow. Nobody in the rooms got years by staring at years. They got them the same way we're getting this one: one day stacked on another. Most of them ordinary, some of them ugly. Every one of them enough.", "So put forever down. It was never ours to hold. Pick up <i>today</i>. It fits in your hands."],
    ["Somewhere tonight there's a folding chair with nobody in it yet. A warm cup of coffee. A few friendly faces. A room that smells like second chances.", "We used to think we were too smart for rooms like that. Too different. Too far gone. Or not far gone enough. Then we sat down, and somebody said something we recognize. It was our story in a stranger's mouth.", "That's the miracle nobody advertises. The moment we realized we were never as alone as the disease of addiction told us. The chair is still there. It doesn't care what we did. It only asks that we sit down and keep coming back."],
    ["There's a phone in your pocket that weighs about six ounces. Except when we need to call our counselor or sponsor. Then it weighs a thousand pounds.", "Funny how that works. We text the dealer at three in the morning without a second thought. But asking for help feels like lifting a truck. That's not weakness talking. That's the disease of addiction, protecting itself. It knows a phone call can kill it.", "So we lift it anyway. We don't need the right words. “Hey, it's me, I'm having a day.” It's a whole sentence. Someone on the other end has been exactly where we are, and they're waiting for that call more than we know. We pick it up. It gets lighter every time."],
    ["Nobody warned us about this part. We put the drugs down, and the feelings showed up all at once, like they'd been waiting in the parking lot for years.", "Anger with nowhere to go. Grief we skipped. Joy so sharp it almost hurts. For a long time we kept all of it at arm's length.", "Here's what the people with time will tell us: feelings aren't facts, and they aren't emergencies. They pass. Every single one of them passes, if we don't use over it. But if a feeling includes wanting to die or hurt yourself, that's an emergency. Tell someone now, or call or text 988. This is what being alive feels like: loud, messy, and ours. We're not broken because it hurts. We're healing because we can finally feel it."],
    ["Recovery doesn't usually look like a movie. No big soundtrack, no sunrise on a mountaintop. Mostly it looks like a made bed. A paycheck that goes where it's supposed to. A promise kept on a Tuesday when no one's watching.", "We used to chase big. Big highs, big plans, big comebacks that never came. Now the miracle is small and quiet, and it happens every day. Showing up on time. Answering the phone. Looking someone in the eye.", "We don't skip the small things. They're not the warm-up to recovery. They are recovery. Stack enough of them together, and one day you'll look up and realize you've built a life."],
    ["If you're reading this, you're still here. Don't rush past that.", "Some of us didn't make it. A lot of us have lost people to the disease of addiction, and we carry their names with us. Every morning we wake up clean, we're doing something they didn't get the chance to do. Some of us feel guilty about that. We don't have to. Staying clean is how we honor them.", "And if yesterday went sideways, if you used, if you ran, if you're reading this from the bottom again, the door didn't lock behind you. It never does. Nobody in the rooms is keeping score. We're just glad you came back.", "Today is new. It doesn't know what you did yesterday. It only knows you're here. So let's start there. Together."],
    ["Powerless is only half of it. The other half is what our lives looked like while we pretended to be in charge. Missed rent. Missed birthdays. Phones we were afraid to answer. We called it bad luck. We called it a rough patch. We called it anything but what it was.", "Unmanageable isn't an insult. It's just the truth. And there's a strange relief in finally saying it out loud. No spin. No excuses. No story about how it wasn't that bad. Once we stop defending the wreckage, we can start clearing it. One piece at a time. Starting with today."],
    ["Hope is a hard word to trust when we've lied to ourselves with it a hundred times. <i>This time will be different. This time I've got it handled.</i>", "So when someone says there's a power that can restore us to sanity, it's fair to be skeptical. Here's the thing, though. We don't have to believe it all at once. We just have to look around the room. People who were worse off than us are laughing. Holding jobs. Raising kids. Something worked for them that never worked when they tried it alone. Call it the group. Call it whatever you want. We don't need a definition. We just need to be willing to believe it might work for us too."],
    ["We are experts at holding on. Holding grudges. Holding secrets. Holding the steering wheel with both fists while the car goes straight into the ditch. Letting go sounds like giving up. It feels like falling.", "But look at what our grip has actually gotten us.", "Letting go doesn't mean we stop caring or stop trying. It means we stop running the whole show on our own broken judgment. We make a decision, and then we make it again tomorrow, and the day after that. Our hands were never built to hold on to this much. Open them. See what lands."],
    ["It usually shows up as a whisper. <i>Just one. Just this weekend. Just to take the edge off.</i>", "The disease of addiction is patient. It doesn't need us to use today. It just needs us to keep a little door open in the back of our minds. We call it a reservation, a someday, a special occasion. That door is how a lot of us went back to the bottom.", "So we close it out loud. We tell someone about the whisper the moment we hear it. Secrets keep it alive. Daylight takes it away. There is no <i>“just one”</i> for us. There's just today. And today, we stay clean."],
    ["A craving feels like it will last forever. It feels like a wall we can't get around, a noise that won't stop until we feed it. Our disease of addiction lies about that, too.", "Cravings rise, crest, and fall. Every single one passes, as long as we don't use over it. So we ride it out. We call someone. We eat something. We go to a meeting, take a walk, take a shower, pray if we pray. We do anything except the one thing. And before long, we notice it's gone, and we're still standing. That's a win. Count it."],
    ["We came in knowing everything. We knew what would work, what wouldn't, and why the people in here were different from us.", "Then we looked around. People whose whole job is helping us get well. People in the next bed who've been exactly where we are. Plenty of people who need this never get the chance. Maybe it's time to let somebody else's experience in. An open mind doesn't mean we believe everything. It means we stop arguing long enough to listen. Some of us say clean. Some of us say sober. It's the same road.", "And if you take medication for addiction as prescribed, that's clean time too. We try the suggestion before we decide it won't work. We let the person who's been here longer finish the sentence. Some of the best things in recovery came wrapped in advice we almost ignored."],
    ["We don't have to be ready. We don't have to be sure. Most of us weren't.", "What we needed was much smaller than that. A little willingness. A crack in the door. Enough to show up one more time, make one more call, try one more thing we swore we'd never do. Willingness isn't a feeling. It's an action. We do it scared. We do it tired. We do it while the voice in our head says this won't work. And somewhere in the doing, the feeling catches up.", "Enough showing up starts to look a lot like faith from the outside. It is."],
    ["Hungry. Angry. Lonely. Tired.", "Four ordinary things, and every one of them can make a perfectly good day feel like an emergency. We used to think we used because life was unbearable. A lot of the time, we'd skipped lunch and slept four hours.", "So before we decide the whole world is falling apart, we check the basics. Eat something. Breathe first. Talk to somebody. Lie down. Recovery isn't always deep. Sometimes it's a sandwich and a nap."],
    ["We replay it. He said, she said. What they said, they did, we should have said back. We've run the tape so many times, we know every word. Holding resentments can feel like justice. It feels like keeping score for the good guys.", "But the person we're angry at usually isn't losing any sleep. We are. We're the ones swallowing the poison and waiting for them to get sick.", "So try something different. Play the tape forward. Where does this one end if we keep running? For a lot of us, it ends with using. We don't have to pretend it didn't happen. We just have to ask what our part was, and what we're willing to set down. If someone abused you, you had no part in that. Talk it through with a counselor or sponsor. Write it out. Let it out of the dark. Freedom is worth more than being right."],
    ["Fear has been driving a lot longer than we've been clean. Fear of being found out. Fear of being alone. Fear that this is all we'll ever be. For years we used to keep it quiet. Now it's loud again, and nothing is muffling it.", "Here's what we learn: fear is a feeling, not a forecast. It tells us a lot about our past and almost nothing true about tomorrow. Courage isn't the absence of fear. It's doing the next right thing with our hands still shaking. We don't need to beat fear today. We just keep it in the passenger seat, not behind the wheel."],
    ["Somebody had to make the coffee. Somebody unlocked the front door, set out the chairs, and stayed late to stack them again.", "For a long time, we never wondered who that somebody was. Then one night, someone handed us the keys. Service sounds like a big word, but it's mostly small things. Greeting the newcomer. Washing the pot. Giving someone a ride. And here's the secret: it's not only for them. When we're busy being useful, there's less room for the self-obsession that kept us sick.", "You don't have to wait until you leave. Stack the chairs after group. Wipe down the table. Say hi to the next person who walks in scared. When you get out, find a home group and grab a job. Any job. It's the easiest way to keep coming back."],
    ["Isolation doesn't feel dangerous. It feels like rest. Like staying in your room tonight, skipping group, not answering when someone knocks.", "That's exactly how it gets in. The disease of addiction does its best work when we're alone, in a quiet room, with nobody asking how we're really doing.", "The answer is almost embarrassingly simple: other people. One conversation in the hallway. One chair in group next to another addict. We don't have to like it. We don't have to say much either. We just have to show up where we can be seen. We stay clean together."],
    ["Some roads still pull at me. I'm not gonna lie. The old neighborhoods. The number saved in my phone from a friend I used to get from. Even the friend who's doing fine and just wants to hang out like old times. I often tell myself I'm strong enough. It would only be to visit.", "But I gotta ask myself a question: why would I want to do that? See, I had to change the people, places and things, and it wasn't a punishment to myself. It was to protect myself. I deleted the numbers. I even started taking a different way home. I found out I had to find new friends. New people. The ones that would call me on my birthday, the ones that would check on me to see if I was still clean, the ones that would care and would be clean themselves.", "Yeah, some of the losses really hurt. But trust me, the road behind us has already shown exactly where it goes. Nowhere but hurt."],
    ["We wanted to be fixed by now. The anger gone, the patience perfect, the old habits erased. Then we snapped at someone at the store and decided we were doing recovery wrong.", "Hold on. Not long ago, would we have even noticed? Would we have even apologized? Would we have stayed clean through it? We're not aiming for perfect. We're aiming for a little better than yesterday. And being honest about where we fell short. Progress is slow, quiet, and real. Look how far you've already walked."],
    ["What's the difference between guilt and shame? Guilt says, I did something bad. Shame says, I am something bad.", "Shame is the one thing that kept us using. It told us we were too far gone, too damaged and too much to fix. Why even try? Shame also loves the dark. It grows in secret. It shrinks the moment we say it out loud to someone who doesn't even flinch.", "That's what the meetings are for. We tell the truth, and if someone nods, it's because they did it too, or they understand. We are not the worst thing we ever did. We're people with a disease, and we're trying to get better, and most of us are. We can put the shame down, and we can forgive ourselves. It was never ours to carry, and we don't have to pass it on."],
    ["We're good at taking other people's inventory. What they did wrong. Why they're the problem. We could write books about everyone else.", "Eventually, recovery hands us a pencil and asks us to start writing about ourselves. That's terrifying, because we know what's in there. Or we think we do.", "Here's what most of us found: the list was shorter than we feared, and full of the same things everyone else had. Fear. Selfishness. Hurt. Not monsters. People. An honest look in the mirror isn't punishment. It's finally seeing clearly enough to change. Do it with a counselor or sponsor. Not alone."],
    ["Discharge day feels like the finish line, but it isn't. It's the starting line, and the first few days out are when a lot of us go back. Not because we wanted to. Because we walked out with no plan, and our old lives had a plan waiting for us.", "So let's create a plan before we leave. Where are we sleeping the first night out? Who's picking us up? Where's the first meeting, and what time does it start? Whose numbers are in our phone? When is the first appointment with your counselor?", "Write it down. Go over it with your counselor or sponsor. A plan won't make you feel ready. It doesn't have to. It just has to be there when the feeling isn't. Today, we start writing our plan."],
    ["We got clean and expected the world to throw a parade. Instead, our family still checks our eyes. Still counts the money. Still flinches when the phone rings late.", "That hurts. And it's fair. We spent years teaching them not to trust us. It's going to take more than a few good weeks to teach them something new. So we stop demanding trust and start earning it. Quietly. Consistently. Day after day, until our actions say what our words never could. Their healing runs on its own clock, not ours. Our job isn't to rush them. Our job is to keep showing up, clean."],
    ["I remember, nobody warned us about Saturday nights. The work week ends, the phone goes quiet, and suddenly there's a whole evening with nothing in it.", "Boredom. See, boredom used to be our cue. The old life was a lot of things, but it was never boring. The disease is happy to remind us this is our sign for a good time.", "So we plan the weekend like it matters, because it does. A meeting, then coffee with whoever's still in the parking lot. A movie. A long ride with a friend. Or even the things we said we'd always learn. Clean fun is a skill that we have to relearn, and like any skill, it's awkward at first. Then one night you realize you laughed until midnight and never once thought about using."],
    ["Some days are just hard. The car won't start. The rent is late. Somebody we love won't call back.", "And on those days, someone at the meeting says they're grateful, and we want to tell them exactly where they can shove their gratitude. But gratitude isn't pretending the bad stuff isn't happening. It's noticing what's still standing in the middle of it. A bed. A phone with a counselor or a sponsor's number in it. A day where the worst thing that happened was bad, and we didn't make it worse. Write three things down tonight you're grateful for. Small ones count. Especially small ones. Gratitude on a bad day is the strongest kind."],
    ["Somebody did this for us. Somebody told the truth in a room we almost didn't walk into.", "For a while, we sat in the back and said nothing. Listening felt like enough. It wasn't. When we keep quiet, nobody knows what we're carrying, and nobody can help us carry it.", "There's an old saying in recovery: <i>we can't keep what we have unless we give it away.</i> Here's what it means. Recovery we keep to ourselves starts to fade. Recovery we say out loud stays real. So raise your hand. Not a speech. Just a quick check-in: here's where I'm at today.", "It isn't for them. It's for us."],
]

CSS = """
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
  background:#f4f3f1;color:#1d1d1d;font-family:Georgia,'Times New Roman',serif;padding:28px}
main{max-width:30rem;width:100%}
.tag{display:inline-block;background:#ffd21f;color:#111;font:700 .95rem/1 'Arial Narrow',Arial,sans-serif;
  letter-spacing:.04em;text-transform:uppercase;padding:.45rem .6rem}
h1{color:#6e1414;font:700 2.6rem/1 'Arial Narrow',Arial,sans-serif;text-transform:uppercase;margin:.6rem 0 1rem}
p{font-size:1.15rem;line-height:1.55;margin:0 0 1rem}
a{color:#6e1414}
.btn{display:inline-block;background:#6e1414;color:#fff;text-decoration:none;font:600 1.05rem/1 Arial,sans-serif;
  padding:.9rem 1.2rem;border-radius:4px;margin:.4rem 0 1.2rem}
.reading p{font-size:1.15rem;line-height:1.65}
.soon{color:#666;font-style:italic}
.hear{background:#fff;border:2px solid #6e1414;border-radius:6px;padding:16px 16px 14px;margin:0 0 1.4rem}
.hear h1{margin:.5rem 0 .8rem}
.hear audio{width:100%}
.hear .why{font:.9rem/1.4 Arial,sans-serif;color:#555;margin:.6rem 0 0}
.credit{font:.8rem/1.4 Arial,sans-serif;color:#777}
.help{border-left:4px solid #ffd21f;background:#fff;padding:.8rem 1rem;font-size:1rem}
small{display:block;color:#777;margin-top:1.6rem;font:.8rem/1.4 Arial,sans-serif}
ol{padding-left:1.4rem;font-size:1.05rem;line-height:1.7}
"""

HELP = ('<p class="help"><strong>If a feeling includes wanting to die or hurt yourself, that is an emergency.</strong> '
        'Tell someone now, or call or text <a href="tel:988">988</a>.</p>')
FOOT = '<small>Clean For Today · © 2026 Sober Elf Studio LLC · soberelf.com · All rights reserved.</small>'

def para(p):
    return html.escape(p).replace("&lt;i&gt;", "<em>").replace("&lt;/i&gt;", "</em>")

AUDIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio")

def audio_file(n):
    """The day's recording, if it has been published: audio/dayNN.mp3 (no names, no tags)."""
    f = f"day{n:02d}.mp3"
    return f if os.path.exists(os.path.join(AUDIO, f)) else ""

DAY_CSS = """<style>
@font-face{font-family:"Anton";src:url(/assets/fonts/anton-latin-400.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Oswald";src:url(/assets/fonts/oswald-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Archivo Black";src:url(/assets/fonts/archivo-black-latin-400.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Gelasio";src:url(/assets/fonts/gelasio-latin-var.woff2) format("woff2");font-weight:400 700;font-display:swap}
@font-face{font-family:"Gelasio";src:url(/assets/fonts/gelasio-latin-var-italic.woff2) format("woff2");font-weight:400 700;font-style:italic;font-display:swap}
.cft{--paper:#f3f0ea;--crim:#7a1c16;--crim2:#c47070;--track:#e2cfcf;--ink:#2a1715;--soft:#6b5a57;--yel:#ffcf1f;
  background:var(--paper) url(/img/cft-paper.jpg) repeat;background-size:640px;color:var(--ink);font-family:"Gelasio",Georgia,serif}
.cft section{border:0;padding:44px 0}
.cft a{color:var(--crim)}.cft a:hover{color:var(--ink)}
.cft .tag{display:inline-block;background:var(--yel);color:#1d1a17;font:400 1.05rem/1 "Archivo Black",Arial,sans-serif;
  letter-spacing:.02em;padding:.55rem .8rem .5rem;margin:0 0 14px}
.cft h1{font-family:"Anton",Impact,sans-serif;text-transform:uppercase;color:var(--crim);font-size:clamp(2.6rem,9vw,4.6rem);
  line-height:.95;letter-spacing:.005em;margin:0;text-shadow:none;transform:scaleY(.86);transform-origin:left bottom}
.cft h1.big{font-family:"Archivo Black",Arial,sans-serif;font-size:clamp(2.4rem,8vw,4.2rem);line-height:1;letter-spacing:-.01em;transform:none}
.cft .prog{margin:16px 0 6px;height:5px;background:var(--track);position:relative;border-radius:1px}
.cft .prog i{position:absolute;left:0;top:0;bottom:0;background:var(--crim)}
.cft .meta{display:flex;justify-content:space-between;font-style:italic;color:var(--soft);font-size:1.05rem}
.cft .meta a{color:var(--soft);text-decoration:none}
.cft audio{width:100%;margin-top:22px}
.ytlink{display:inline-flex;align-items:center;gap:8px}.yt{flex:none}
.cft .why{color:var(--soft);font-size:.98rem;margin:10px 0 0}
.cft .reading p{font-size:1.28rem;line-height:1.72;max-width:660px;margin:0 0 1.1em}
.cft .reading em{font-style:italic}
.cft .credit{color:var(--soft);font-size:.95rem;font-style:italic}
.cft .btn{font-family:"Archivo Black",Arial,sans-serif;letter-spacing:.04em;font-size:.9rem;border-radius:3px}
.cft .btn.main{background:var(--crim);border-color:var(--crim);color:#fff}
.cft .btn.main:hover{background:var(--ink);border-color:var(--ink);color:#fff}
.cft .btn.alt{background:transparent;border:2px solid var(--crim);color:var(--crim)}
.cft .btn.alt:hover{background:var(--crim);color:#fff}
.cft .pager{display:flex;flex-wrap:wrap;gap:12px;margin-top:10px}
.cft .pager .btn{flex:1 1 180px}
.cft .lead{color:var(--soft);font-size:1.2rem;max-width:640px}
.cft .btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.cft ol.days{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.cft ol.days a{display:block;background:rgba(255,253,247,.55);border:1px solid var(--track);border-left:6px solid var(--crim);border-radius:3px;
  padding:12px 14px;text-decoration:none;color:var(--crim)}
.cft ol.days a:hover{border-color:var(--crim)}
.cft ol.days .n{display:inline-block;background:var(--yel);color:#1d1a17;font:400 .78rem/1 "Archivo Black",Arial,sans-serif;padding:.35rem .5rem;margin-bottom:8px}
.cft ol.days .t{display:block;font:400 1.5rem/1.1 "Oswald","Anton",Impact,sans-serif;text-transform:none;letter-spacing:.01em}
.cft ol.days em{display:block;color:var(--soft);font-size:.9rem;margin-top:4px}
</style>
"""

def page(title, desc, body):
    h = head(html.escape(title), html.escape(desc))
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    h = h.replace('</head>', DAY_CSS + '</head>', 1)
    return h + top("/day/") + '<div class="cft">\n' + body + '</div>\n' + SITE_FOOT

def masthead(n, title):
    pct = round(n / 28 * 100, 2)
    return (f'<span class="tag">DAY {n}</span>\n<h1>{html.escape(title)}</h1>\n'
            f'<div class="prog" aria-hidden="true"><i style="width:{pct}%"></i></div>\n'
            f'<p class="meta"><span>day {n} of 28</span><a href="/day/">Clean For Today</a></p>\n')

YT_ICON = '<svg class="yt" viewBox="0 0 28 20" width="24" height="17" aria-hidden="true" focusable="false"><rect width="28" height="20" rx="5" fill="#FF0000"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>'

def day_page(n, title):
    text = "\n".join(f"<p>{para(p)}</p>" for p in SCRIPTS[n - 1])
    mp3 = audio_file(n)
    if mp3:
        yt = VIDEOS[n - 1][1].strip()
        ytl = (f'<p class="why"><a class="ytlink" href="https://www.youtube.com/watch?v={html.escape(yt)}">'+YT_ICON+f'Watch Day {n} on YouTube</a></p>\n'
               if yt else '')
        player = (f'<audio controls preload="none" src="/audio/{mp3}"></audio>\n'
                  '<p class="why">Every day is spoken by someone who has been in treatment for addiction. '
                  'Their names stay private.</p>\n' + ytl)
        credit = ''
    else:
        player = '<p class="why">The recording for this day is coming soon. The reading is below.</p>\n'
        credit = ''
    prev = f'<a class="btn alt" href="/day/{n-1}/">&larr; Day {n-1}</a>' if n > 1 else ''
    nxt = f'<a class="btn main" href="/day/{n+1}/">Day {n+1} &rarr;</a>' if n < 28 else '<a class="btn main" href="/booklet/">Get the free PDF</a>'
    body = (f'<section><div class="wrap">\n{masthead(n, title)}{player}</div></section>\n'
            f'<section style="padding-top:8px"><div class="wrap">\n<div class="reading">\n{text}\n</div>\n{credit}'
            f'<div class="pager">{prev}{nxt}</div>\n'
            f'<p style="margin-top:22px"><a href="/day/">See all 28 days</a> &middot; <a href="/">Home</a></p>\n'
            f'</div></section>\n')
    return page(f"Day {n}: {title} · Clean For Today", f"Clean For Today, Day {n}: {title}.", body)

def index_page():
    items = []
    for n, (title, _) in enumerate(VIDEOS, 1):
        soon = "" if audio_file(n) else "<em>Recording coming soon</em>"
        items.append(f'<li><a href="/day/{n}/"><span class="n">DAY {n}</span><span class="t">{html.escape(title)}</span>{soon}</a></li>')
    body = ('<section><div class="wrap">\n<span class="tag">YOUR FIRST 28 DAYS</span>\n<h1>Clean For Today</h1>\n'
            '<div class="prog" aria-hidden="true"><i style="width:100%"></i></div>\n'
            '<p class="lead" style="margin-top:18px">One short page for each of your first 28 days clean. Each one is read out loud by someone who has been in treatment for addiction. Listen here, or print the free booklet and keep it in your pocket. Nobody here is going to lecture you. We&#8217;re just glad you&#8217;re here.</p>\n'
            '<div class="btns"><a class="btn main" href="/day/1/">Start at Day 1</a><a class="btn alt" href="/booklet/">Get the free PDF</a></div>\n'
            '</div></section>\n<section style="padding-top:8px"><div class="wrap">\n<ol class="days">\n' + "\n".join(items) + '\n</ol>\n</div></section>\n')
    return page("Clean For Today · All 28 days", "All 28 days of Clean For Today, each read by someone who has been in treatment for addiction.", body)

if __name__ == "__main__":
    assert len(VIDEOS) == 28 and len(SCRIPTS) == 28
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "day")
    os.makedirs(root, exist_ok=True)
    with open(os.path.join(root, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page())
    for n, (title, url) in enumerate(VIDEOS, 1):
        d = os.path.join(root, str(n)); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(day_page(n, title))
    live = sum(1 for n in range(1, 29) if audio_file(n))
    print(f"Wrote day/index.html and day/1–28. {live} have a recording, {28 - live} say it is coming soon.")
