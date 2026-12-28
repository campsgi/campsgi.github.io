import os, re, sys, time
VER = time.strftime("%Y%m%d%H%M")
OUT = sys.argv[1]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{extra}
<link rel="icon" type="image/png" href="img/sgi-logo-sm.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={ver}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div id="site-header"></div>
<noscript><p class="wrap"><a href="index.html">Home</a> · <a href="about.html">About</a> · <a href="programs.html">Programs</a> · <a href="dates.html">Dates</a> · <a href="pricing.html">Tuition</a> · <a href="tour.html">Tour</a> · <a href="staff.html">Staff</a> · <a href="contact.html">Contact</a> · 949.381.5610</p></noscript>
<main id="main">
"""
TAIL = """</main>
<div id="site-footer"></div>
<script src="js/site.js?v={ver}"></script>{forms}
</body>
</html>
"""

def page(fname, title, desc, body, forms=False, noindex=False):
    extra = '\n<meta name="robots" content="noindex">' if noindex else ""
    if fname == "index.html":
        extra += '\n<meta name="claude:search" content="A multi-page website for a Jewish summer day camp in Huntington Beach, California. Visitors read about programs, dates, tuition and the campus, and fill in tour, contact and staff application forms. Navy, sage and lime green to match the camp logo, with serif headings. A camp website or summer camp homepage.">'
    html = HEAD.format(title=title, desc=desc, extra=extra, ver=VER) + body.strip() + "\n" + TAIL.format(
        forms='\n<script src="js/forms.js?v=' + VER + '"></script>' if forms else "", ver=VER)
    html = add_feat_photos(html)
    if fname == "404.html":   # shown at any address, so its links must start from the site root
        html = re.sub(r'(href|src)="(?!https?:|#|/|tel:|mailto:)', r'\1="/', html)
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)

def add_feat_photos(html):
    # An activity tile gets a photo background when img/activities/<slug>.jpg exists.
    import re
    def rep(m):
        cls, name = m.group(1), m.group(2)
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&amp;", "and")).strip("-")
        if os.path.exists(os.path.join(OUT, "img", "activities", slug + ".jpg")):
            return ('<div class="feat %s has-photo" style="background-image:url(\'img/activities/%s.jpg\')"><h3>%s</h3>'
                    % (cls.strip(), slug, name))
        return m.group(0)
    return re.sub(r'<div class="feat ([^"]*)"><h3>([^<]+)</h3>', rep, html)

def hero(title, sub, key):
    return f"""<section class="page-hero"><div class="wrap">
<h1 data-text="{key}.title">{title}</h1>
<p data-text="{key}.intro">{sub}</p>
</div></section>
"""

STATUS = '<div class="form-status" data-status role="status" aria-live="polite"></div>'
HONEYPOT = '<div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>'

# ---------------- HOME ----------------
page("index.html", "Silver Gan Israel Day Camp | Huntington Beach",
 "Orange County's Jewish summer day camp: 11 acres of adventure, creativity and Jewish pride in Huntington Beach. Summer 2027 starts June 21.", f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<span class="badge" data-text="home.badge">☀️ Summer 2027 · June 21 – August 13</span>
<h1 data-text="home.title">Where summer feels like home.</h1>
<p class="lead" data-text="home.lead">Orange County's premier Jewish summer camp, packed with adventure, creativity and Jewish pride on an 11-acre campus in Huntington Beach.</p>
<div class="countdown" data-countdown aria-live="off">
<span class="cd-label">Camp starts in</span>
<div class="cd-units"><div><b data-cd="d">–</b><small>days</small></div><div><b data-cd="h">–</b><small>hours</small></div><div><b data-cd="m">–</b><small>minutes</small></div><div><b data-cd="s">–</b><small>seconds</small></div></div>
</div>
<div class="actions">
<a class="btn" href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Register for 2027</a>
<a class="btn alt" href="tour.html">Book a tour</a>
</div>
</div>
<figure class="hero-photo"><img src="img/photos/hero.jpg" alt="Two smiling campers in a colorful ball pit" width="960" height="1128"></figure>
</div></section>

<section><div class="wrap">
<div class="grid four">
<div class="stat"><b>11</b><span>acres of camp</span></div>
<div class="stat"><b>8</b><span>weeks of summer</span></div>
<div class="stat"><b>K–8</b><span>grades served</span></div>
<div class="stat"><b>ACA</b><span>accredited camp</span></div>
</div>
</div></section>

<section class="video-sec"><div class="wrap">
<div class="section-head center" style="margin-left:auto;margin-right:auto">
<span class="eyebrow">See for yourself</span>
<h2>A summer at Silver Gan Israel</h2>
</div>
<div class="video" data-yt="xX1GIPeIYqQ">
<button type="button" class="video-play" aria-label="Play the Silver Gan Israel video">
<img src="https://i.ytimg.com/vi/xX1GIPeIYqQ/hqdefault.jpg" alt="" loading="lazy">
<span class="play-icon" aria-hidden="true"></span>
</button>
</div>
<p class="center mt"><a href="songs.html">🎵 Listen to our camp songs and sing along</a></p>
</div></section>

<section class="why"><div class="wrap">
<div class="section-head center" style="margin-left:auto;margin-right:auto">
<span class="eyebrow">Why SGI</span>
<h2>Why families choose Silver Gan Israel</h2>
</div>
<div class="why-grid">
<div class="why-card"><div class="why-icon" aria-hidden="true">✡️</div><h3>Proud to be Jewish</h3><p>Jewish songs, stories and traditions are part of every fun-filled day, so campers grow up proud of who they are.</p></div>
<div class="why-card"><div class="why-icon" aria-hidden="true">🌟</div><h3>Role models they look up to</h3><p>Our counselors become the role models campers look up to, and the ones they still talk about years later.</p></div>
<div class="why-card"><div class="why-icon" aria-hidden="true">📵</div><h3>Counselors who are all in</h3><p>Parents tell us what they love most: our counselors are right there with the kids, playing and caring, not on their phones.</p></div>
<div class="why-card"><div class="why-icon" aria-hidden="true">🎢</div><h3>So much to do</h3><p>From the water park and Inflat-O-Zone to archery, the SGI Speedway and silent disco, there&rsquo;s always something new to try on our 11-acre campus.</p></div>
<div class="why-card"><div class="why-icon" aria-hidden="true">🤝</div><h3>Every Jewish child is welcome</h3><p>Whatever their background, affiliation or level of observance, every Jewish child belongs at SGI, and scholarships help make camp possible for every family.</p></div>
<div class="why-card"><div class="why-icon" aria-hidden="true">✅</div><h3>ACA accredited</h3><p>SGI is accredited by the American Camp Association, which means we meet up to 300 standards for health, safety and program quality.</p></div>
</div>
</div></section>

<section class="tint"><div class="wrap">
<div class="section-head">
<span class="eyebrow">Our groups</span>
<h2>A camp for every age</h2>
<p>Campers are grouped by age so every child gets the right mix of fun, challenge and care.</p>
</div>
<div class="grid three">
<div class="card top-sun"><span class="tag">Entering K–1st</span><h3>L'il Giants</h3><p data-text="home.giants">Age-appropriate fun on campus every day, with a limited number of off-campus trips just right for little ones.</p></div>
<div class="card top-sky"><span class="tag">Entering 2nd–3rd</span><h3>Explorers</h3><p data-text="home.explorers">More trips and more variety: athletics, arts and active fun with coaches, artists and specialists alongside counselors.</p></div>
<div class="card top-grass"><span class="tag">Entering 4th–8th</span><h3>Sabras &amp; Maccabees</h3><p data-text="home.older">Advanced programming with longer trips, overnights, Shabbatons and team-building for older campers.</p></div>
</div>
<p class="note mt">Have a younger child? The <a href="https://hebrewacademypreschool.org" target="_blank" rel="noopener">Hebrew Academy Preschool</a> runs its own Kiddy Camp on the same campus, so siblings can be dropped off in one place.</p>
<p class="mt"><a class="btn navy" href="programs.html">See all programs</a></p>
</div></section>

<section><div class="wrap">
<div class="section-head">
<span class="eyebrow">Around camp</span>
<h2>Every day is an adventure</h2>
<p>Here's a peek at what campers get to enjoy on our 11-acre campus.</p>
</div>
<div class="new-band">
<span class="new-tag">New for 2027</span>
<div class="feats four">
<div class="feat is-new"><h3>Lego Lab</h3><p>Build, create and imagine in our brand-new Lego space.</p></div>
<div class="feat is-new"><h3>Interactive Projector Play</h3><p>Games projected onto the floor. Jump, chase and play!</p></div>
<div class="feat is-new"><h3>New Arcade Games</h3><p>Fresh arcade favorites for friendly competition.</p></div>
<div class="feat is-new"><h3>New Speedway Track</h3><p>The SGI Speedway gets a brand-new track this summer.</p></div>
</div>
</div>
<div class="feats mt">
<div class="feat "><h3>Hammock Village</h3><p>A shady spot to swing, relax and recharge with friends. Grab a book from the Hammock Library while you chill.</p></div>
<div class="feat "><h3>Water Park</h3><p>Paddle boating on the “lake” and expansive water slide options. Occasional bonus: the foam pit!</p></div>
<div class="feat "><h3>Inflat-O-Zone</h3><p>4,500 square feet of pure inflatable fun, with jumping pads, a wrecking ball, ball pits, an obstacle course, slides and climbing towers.</p></div>
<div class="feat "><h3>Archery</h3><p>Draw back, aim and let it fly! Campers build focus and real archery skills, plus some serious bullseye bragging rights.</p></div>
<div class="feat "><h3>Speedway</h3><p>Hit the track at our very own SGI Speedway.</p></div>
<div class="feat "><h3>Game Room</h3><p>Ping pong, air hockey, foosball, pop-a-shot basketball and other great arcade games. Plus occasional karaoke and an interactive light game!</p></div>
<div class="feat "><h3>Life-Size Foosball</h3><p>Bring foosball to life! Campers become the players, holding on and teaming up to kick the ball down the field.</p></div>
<div class="feat "><h3>BAM: Balance And Movement</h3><p>Ride pedal-powered scooters, RipSticks, wiggle bikes and more.</p></div>
<div class="feat "><h3>Fort Haven</h3><p>Explore, build and dream up your own Fort Haven creations with Nugget couches, slides and more.</p></div>
<div class="feat "><h3>Swimming Pools</h3><p>A covered Junior Olympic-size pool, plus a covered wader pool for our younger campers. Easy-to-get-into, 90-degree water with certified lifeguards.</p></div>
<div class="feat "><h3>Imaginarium</h3><p>A huge selection of building manipulatives and life-size games. If you dream it, you build it!</p></div>
<div class="feat "><h3>Innovation Station</h3><p>Hands-on building, tinkering, discovery and magnet fun, plus Chomp Saws for cardboard creations.</p></div>
<div class="feat "><h3>Level Up Lounge</h3><p>Our oldest campers' own space to chill, hang out, play, dance or just be.</p></div>
<div class="feat "><h3>Silent Disco</h3><p>There's nothing like marching to your own beat! Get up and dance, or play fun games with silent disco.</p></div>
</div>
</div></section>


<section><div class="wrap">
<div class="guide-band">
<a class="guide-cover" href="https://7945075f.flowpaper.com/Booklet55x85incheswithLinks/#page=1" target="_blank" rel="noopener"><img src="img/camp-guide-cover.jpg" alt="Cover of the Silver Gan Israel Summer Camp guide" width="416" height="643" loading="lazy"></a>
<div><span class="eyebrow">Our camp guide</span><h2>See it all in our camp guide</h2>
<p>Flip through our full-color guide to Silver Gan Israel, with every activity, our campus, and videos you can click to watch.</p>
<a class="btn" href="https://7945075f.flowpaper.com/Booklet55x85incheswithLinks/#page=1" target="_blank" rel="noopener">Flip through the guide</a></div>
</div>
</div></section>

<section class="photo-strip"><div class="wrap">
<div class="section-head"><span class="eyebrow">Photos of the week</span><h2>A peek at summer</h2></div>
<div class="photos">
<img src="img/photos/mini-car.jpg" alt="Two campers riding a mini car" loading="lazy">
<img src="img/photos/ride.jpg" alt="Campers on a ride" loading="lazy">
<img src="img/photos/animal.jpg" alt="Camper meeting an animal" loading="lazy">
<img src="img/photos/card-game.jpg" alt="Campers playing a card game" loading="lazy">
<img src="img/photos/showtime.jpg" alt="Campers at SGI Showtime" loading="lazy">
<img src="img/photos/mascot.jpg" alt="Camper with the Gan Izzy mascot" loading="lazy">
</div>
<p class="center mt"><a class="btn navy" href="photos.html">See more photos</a></p>
<p id="follow-links" class="follow mt"></p>
</div></section>
<section class="tint" id="reviews"><div class="wrap">
<div class="section-head"><span class="eyebrow">From our families</span><h2>Why parents choose SGI</h2></div>
<div class="grid three">
<div class="quote"><p>&ldquo;We are very happy to have discovered the warm, accepting and educational experience at SGI Summer Camp.&rdquo;</p><cite>Stacey, Rossmoor</cite></div>
<div class="quote"><p>&ldquo;Thank you for an amazing time in camp. I appreciate all the staff does for the kids.&rdquo;</p><cite>Melissa, Newport Beach</cite></div>
<div class="quote"><p>&ldquo;Thank you for taking care of my kid. Thank you for loving my kid and showing that love and that care.&rdquo;</p><cite>SGI parent</cite></div>
</div>
<div class="grid two" style="margin-top:22px">
<div class="quote"><p>&ldquo;Their experience at Camp SGI was undoubtedly the best camp experience they ever had&hellip;&rdquo;</p><cite>Ilan and Melanie</cite></div>
<div class="quote"><p>&ldquo;Even though you run a large camp with a lot of students, I did not feel like she was just a number.&rdquo;</p><cite>Deborah, San Clemente</cite></div>
</div>
<p class="center mt">Read more reviews on <a href="https://www.google.com/maps/search/?api=1&amp;query=Silver+Gan+Israel+Day+Camp+14401+Willow+Lane+Huntington+Beach" target="_blank" rel="noopener">Google</a> and <a href="https://www.yelp.com/biz/silver-gan-israel-day-camp-huntington-beach" target="_blank" rel="noopener">Yelp</a>.</p>
</div></section>

<section><div class="wrap">
<div class="talk-band">
<div class="talk-icon" aria-hidden="true">💬</div>
<div class="talk-text"><h2>Questions? Let&rsquo;s talk.</h2><p>Call us and a real person will pick up, or send us a message and we&rsquo;ll get right back to you.</p></div>
<div class="talk-btns"><a class="btn" href="tel:+19493815610">📞 Call 949.381.5610</a><a class="btn ghost" href="contact.html">Send a message</a></div>
</div>
<div class="cta-band">
<div><h2 data-text="home.cta">Summer 2027 starts June 21</h2><p>Early-bird 5% off through March 9 (3-week minimum).</p></div>
<a class="btn" href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Register now</a>
</div>
</div></section>
""")

# ---------------- ABOUT ----------------
page("about.html", "About | Silver Gan Israel Day Camp",
 "Our mission, our leadership and our 11-acre campus in Huntington Beach.",
 hero("About Silver Gan Israel", "A fun, meaningful Jewish camp experience for children from every Jewish background.", "about") + """
<section><div class="wrap grid two">
<div>
<span class="eyebrow">Our mission</span>
<h2>Happy kids, safe days, real values</h2>
<p data-text="about.mission1">We want every child to have a fun, meaningful Jewish camp experience, whatever their background. Our staff loves making kids smile, and we hold ourselves to high standards of safety and program quality.</p>
<p data-text="about.mission2">Camp is a nurturing place where children learn to share, to respect others and to care for one another. We keep parents in the loop with regular communication, and we build a culture of happiness through a team of positive, upbeat role models.</p>
</div>
<div class="card top-sky">
<h3>Our campus</h3>
<p>We're on the 11-acre Hebrew Academy campus at 14401 Willow Lane, Huntington Beach, close to the 405 and 22 freeways.</p>
<ul class="check">
<li>Junior Olympic-size pool and wader pool, both covered</li>
<li>3 basketball &amp; 3 volleyball courts</li>
<li>2 gaga courts &amp; outdoor laser tag</li>
<li>Hockey rink &amp; baseball diamond</li>
<li>Full-size soccer fields &amp; grassy fields</li>
<li>Preschool &amp; kindergarten playgrounds</li>
<li>Auditorium &amp; air-conditioned rooms</li>
</ul>
</div>
</div></section>

<section class="tint" id="history"><div class="wrap">
<div class="section-head" style="margin-bottom:0"><span class="eyebrow">Since 1970</span><h2>From 18 campers to a summer tradition</h2>
<p>Silver Gan Israel opened in 1970 as a small camp with 18 campers. Today we're part of the largest network of Jewish day camps in the world, and many of our campers wait all year to come back.</p></div>
</div></section>

<section id="accreditation"><div class="wrap">
<div class="card" style="display:flex;gap:24px;align-items:center;flex-wrap:wrap">
<img src="img/aca-accredited.png" alt="American Camp Association Accredited" width="150" height="93">
<div style="flex:1;min-width:240px"><h3>Accredited by the American Camp Association</h3>
<p style="margin:0">ACA accreditation is voluntary. It means an independent review of our staff qualifications, health and safety, emergency planning and program quality against standards that go beyond state licensing. Parents can confirm any camp's accreditation on the <a href="https://www.acacamps.org" target="_blank" rel="noopener">ACA website</a>.</p></div>
</div>
</div></section>

<section class="tint"><div class="wrap">
<div class="section-head"><span class="eyebrow">Leadership</span><h2>The people behind camp</h2></div>
<div class="grid three">
<div class="card"><span class="tag">Co-Director</span><h3>Sender Engel</h3><p data-text="about.sender">Has co-directed SGI for over 20 years after growing up here as a camper and counselor. He has run camps abroad and is also a bus driver, rabbi, EMT and archery instructor. All year long, he leads holiday workshops for kids through JCrafts OC.</p></div>
<div class="card"><span class="tag">Co-Director</span><h3>Chami Engel</h3><p data-text="about.chami">A New York native and part of camp for over 10 years, Chami co-directs SGI with warmth and a big heart. She looks after our staff, handles everything after hours, and is deeply involved in the kitchen and menu planning for all of our many events.</p></div>
<div class="card"><span class="tag">Front Desk</span><h3>Tamar Breton</h3><p data-text="about.tamar">She has kept the front desk running for 20 years: phones, lunches, first aid and the many details that keep each day smooth.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="card top-grass" style="margin-bottom:28px"><span class="tag">Year-round</span><h3>JCrafts OC</h3><p>SGI's year-round program brings hands-on Jewish workshops, like the Olive Press, to schools, preschools and Hebrew schools across Orange County.</p><a href="https://jcraftsoc.com" target="_blank" rel="noopener">Visit jcraftsoc.com →</a></div>
<div class="cta-band"><div><h2>See it for yourself</h2><p>Tour the campus and meet the team.</p></div><a class="btn" href="tour.html">Book a tour</a></div>
</div></section>
""")

# ---------------- PROGRAMS ----------------
page("programs.html", "Programs | Silver Gan Israel Day Camp",
 "L'il Giants, Explorers, and Sabras & Maccabees: age groups from kindergarten through 8th grade.",
 hero("Programs", "Three age groups, one big camp family. Every group gets individual attention and staff-to-camper ratios that meet or beat American Camp Association recommendations.", "programs") + """
<section class="pt0"><div class="wrap"><p class="guide-link">📖 Want the full picture? <a href="https://7945075f.flowpaper.com/Booklet55x85incheswithLinks/#page=1" target="_blank" rel="noopener">Flip through our camp guide</a>, with every activity and videos you can click to watch.</p></div></section>
<section><div class="wrap grid three">
<div class="card top-sun"><span class="tag">Entering K–1st grade</span><h3>L'il Giants</h3>
<p data-text="programs.giants">Our youngest campers spend their days enjoying age-appropriate activities right here on our 11-acre campus, with a limited number of off-campus trips.</p>
<ul class="check"><li>Swimming</li><li>Sports, arts &amp; music</li><li>Playgrounds &amp; lawn games</li></ul></div>
<div class="card top-sky"><span class="tag">Entering 2nd–3rd grade</span><h3>Explorers</h3>
<p data-text="programs.explorers">A structured day mixing athletics, arts and active pursuits, with more trips than the youngest group. About 20 coaches, artists and specialists work alongside counselors.</p>
<ul class="check"><li>Swimming</li><li>Sports with real coaches</li><li>Arts &amp; specialty workshops</li></ul></div>
<div class="card top-grass"><span class="tag">Entering 4th–8th grade</span><h3>Sabras (girls) &amp; Maccabees (boys)</h3>
<p>Full access to our coaches and specialists, plus programming built for older kids who want more.</p>
<ul class="check"><li>Longer trips &amp; overnights</li><li>Shabbatons (weekend retreats)</li><li>Team-building &amp; leadership</li><li>The Level Up Lounge</li></ul></div>
</div>
<div class="wrap"><p class="note mt">Have a younger child? The <a href="https://hebrewacademypreschool.org" target="_blank" rel="noopener">Hebrew Academy Preschool</a> runs its own Kiddy Camp on the same campus, so siblings can be dropped off in one place.</p></div>
</section>

<section class="tint"><div class="wrap">
<div class="section-head"><span class="eyebrow">Around camp</span><h2>What campers love</h2></div>
<ul class="pill-list">
<li>🏊 Swimming</li><li>🚌 Weekly trips</li><li>🥖 Friday challah baking</li><li>🧗 Zip lines</li><li>🎯 Archery</li><li>🔦 Laser tag</li><li>🏀 Basketball</li><li>⚽ Soccer</li><li>🏐 Volleyball</li><li>🏒 Hockey</li><li>⚾ Baseball</li><li>🟢 Gaga</li><li>🎨 Arts &amp; crafts</li><li>🎵 Music &amp; camp songs</li><li>🧩 Imaginarium lawn games</li><li>🔧 Innovation Station</li><li>🏁 SGI Speedway</li>
</ul>
</div></section>

<section id="activities"><div class="wrap">
<div class="section-head"><span class="eyebrow">Activity guide</span><h2>What to expect, and who it's for</h2><p>Some activities have age limits or safety rules. This isn't the full list, and activities can change.</p></div>
<div class="act-grid">
<div class="act"><h3>Archery</h3><p>For campers entering 2nd grade and up, led by a certified archery coach, with safety rules, instruction and practice.</p></div>
<div class="act"><h3>Swimming</h3><p>A few days a week, in a wader pool up to 3 feet deep and a Junior Olympic-size pool up to 5 feet deep. We don't swim during the first nine days of the Hebrew month of Av; campers have other water activities instead.</p></div>
<div class="act"><h3>Water Park</h3><p>Water slides in different heights, splash pads, paddle boats and an occasional foam pit.</p></div>
<div class="act"><h3>Water Tag</h3><p>Campers wear water tag vests and aim for the other team.</p></div>
<div class="act"><h3>BAM: Balance And Movement</h3><p>Pedal-powered scooters, plasma cars, pogo sticks, stilts and more. Helmets are required.</p></div>
<div class="act"><h3>Bungee Trampolines</h3><p>Campers jump high in a fitted harness, supervised by trained professionals.</p></div>
<div class="act"><h3>Bubble Soccer</h3><p>Soccer inside a big cushion of air, for older campers.</p></div>
<div class="act"><h3>Baseball</h3><p>Played with soft balls, usually for older campers.</p></div>
<div class="act"><h3>Pickleball</h3><p>A favorite on our pickleball courts.</p></div>
<div class="act"><h3>9 Square in the Air</h3><p>A fast mix of four square and volleyball.</p></div>
<div class="act"><h3>Laser Tag</h3><p>Played outdoors on our fields and playgrounds.</p></div>
<div class="act"><h3>Baking</h3><p>Blending, mixing, cooking and food art, plus challah every week.</p></div>
<div class="act"><h3>Board Games</h3><p>Dozens of games to share with friends.</p></div>
<div class="act"><h3>Shows</h3><p>Bird shows, science shows, basketball shows and more.</p></div>
<div class="act"><h3>Field trips</h3><p>Most campers go on 4 to 5 trips over the summer, such as amusement parks, museums, ropes courses, roller skating and batting cages.</p></div>
</div>
</div></section>

<section><div class="wrap grid two">
<div class="card"><h3>Trips</h3><p data-text="programs.trips">All trips are included in tuition. Younger groups often travel together, and older groups take longer trips and overnights.</p></div>
<div class="card"><h3>Jewish pride, every day</h3><p data-text="programs.jewish">Children from all Jewish backgrounds feel at home here. Kids learn through song, holidays, Friday challah and counselors who model kindness and pride in Judaism.</p></div>
</div></section>
""")

# ---------------- DATES ----------------
weeks = [("Week 1","June 21 – June 25"),("Week 2","June 28 – July 2"),("Week 3","July 5 – July 9"),("Week 4","July 12 – July 16"),
         ("Week 5","July 19 – July 23"),("Week 6","July 26 – July 30"),("Week 7","August 2 – August 6"),("Week 8","August 9 – August 13")]
rows = "\n".join(f'<tr><td><b>{w}</b></td><td data-text="dates.w{i+1}">{d}</td></tr>' for i,(w,d) in enumerate(weeks))
page("dates.html", "Dates & Hours | Silver Gan Israel Day Camp",
 "Summer 2027 camp weeks, daily hours and extended care.",
 hero("Dates &amp; Hours", "Summer 2027 · Monday–Friday · Flexible weekly enrollment, two-week minimum.", "dates") + f"""
<section><div class="wrap grid two">
<div>
<h2>Summer 2027 weeks</h2>
<table><thead><tr><th>Week</th><th>Dates</th></tr></thead><tbody>
{rows}
</tbody></table>
</div>
<div>
<h2>Daily schedule</h2>
<div class="card top-sun">
<h3>Regular camp day</h3>
<p><b data-text="dates.hours">9:15 AM – 3:30 PM</b></p>
<ul class="check"><li>Drop-off: <span data-text="dates.dropoff">8:55 – 9:15 AM</span></li><li>Pick-up: <span data-text="dates.pickup">3:30 – 3:50 PM</span></li></ul>
</div>
<div class="card top-sky mt">
<h3>Extended care</h3>
<ul class="check"><li>Morning: <span data-text="dates.am">7:30 – 8:55 AM</span></li><li>Afternoon: <span data-text="dates.pm">3:50 – 5:30 PM</span></li></ul>
<p style="margin-top:10px"><b data-text="dates.ecprice">$8 per session</b> when reserved by 12:00 PM the Friday before. <span data-text="dates.ecprice2">Unreserved sessions are $12.</span></p>
</div>
</div>
</div></section>
""")

# ---------------- PRICING ----------------
page("pricing.html", "Tuition & Financial Aid | Silver Gan Israel Day Camp",
 "Three-tier tuition on the honor system, sibling and early-bird discounts, scholarships and grants.",
 hero("Tuition &amp; Financial Aid", "We use a voluntary three-tier tuition on the honor system. Every child gets the exact same camp experience, whatever tier you choose.", "pricing") + """
<section><div class="wrap grid three">
<div class="card top-sky"><span class="tag">Tier I · Direct cost</span><div class="price"><span data-text="pricing.t1">$435</span> <small>/ week</small></div><p class="mt">Best reflects the full cost of running camp.</p></div>
<div class="card top-grass"><span class="tag">Tier II · Partially subsidized</span><div class="price"><span data-text="pricing.t2">$350</span> <small>/ week</small></div><p class="mt">For families with financial need.</p></div>
<div class="card top-sun"><span class="tag">Tier III · Subsidized</span><div class="price">Varies</div><p class="mt">If your need goes beyond Tier II, register under Tier II and then complete a scholarship application.</p></div>
</div></section>

<section class="tint"><div class="wrap grid two">
<div>
<h2>What's included</h2>
<ul class="check"><li>All trips and activities</li><li>Programming and specialists</li></ul>
<h3 class="mt">Not included</h3>
<ul>
<li>Transportation: <span data-text="pricing.bus">$6 per segment, max $42/week</span></li>
<li>Lunch: <span data-text="pricing.lunch">$6/day pre-ordered, $7 day-of</span></li>
<li>Extended care: <span data-text="pricing.ec">$8 per session reserved ahead, $12 unreserved</span></li>
</ul>
<p class="muted">Camp fees may be tax deductible (Tax ID 33-0688036). Please check with your tax professional.</p>
</div>
<div>
<h2>Discounts</h2>
<p class="muted">Applied automatically at checkout, with a minimum of 3 weeks.</p>
<table><tbody>
<tr><td>Early bird (through <span data-text="pricing.earlybird">March 9</span>)</td><td><b>5%</b></td></tr>
<tr><td>2nd child</td><td><b>5%</b></td></tr>
<tr><td>3rd child</td><td><b>15%</b></td></tr>
<tr><td>4th child</td><td><b>30%</b></td></tr>
</tbody></table>
</div>
</div></section>

<section><div class="wrap">
<div class="section-head"><span class="eyebrow">Help paying for camp</span><h2>Grants &amp; scholarships</h2></div>
<div class="grid two">
<div class="card"><h3>SGI Scholarship Aid</h3><p>Our own scholarship fund, supported by generous donors.</p><a href="https://docs.google.com/forms/d/e/1FAIpQLSesJ8xCWiFKlkwk8fLcHvttSBIx3bT5Bh-TQvncaKeW-OtwtQ/viewform" target="_blank" rel="noopener">Apply for a scholarship →</a></div>
<div class="card"><h3>Jewish Long Beach Grant</h3><p>For residents of Long Beach and West Orange County. Applications open February 1. Deadline: <span data-text="pricing.jlb">February 16</span>.</p><a href="https://forms.office.com/pages/responsepage.aspx?id=Wp_n4XAeXkOnOU4BmKnsYWJCmdz4AnNDmlQ1yatr4ERURDM2TEZSMlpIUkQ3TTBMR1AyM0ZaVjdRVyQlQCN0PWcu&amp;route=shorturl" target="_blank" rel="noopener">Apply for the grant →</a></div>
<div class="card"><h3>Passport to Jewish Life</h3><p>From the Jewish Federation of Orange County, for Orange County residents in grades 3–12. Applications are open <span data-text="pricing.passport">January 24 – March 7, 2027</span>.</p><a href="https://jewishorangecounty.org/passport-to-jewish-life" target="_blank" rel="noopener">Learn more and apply →</a></div>
<div class="card"><h3>Jewish Free Loan Association</h3><p>Interest-free loans for camp tuition.</p><a href="https://www.jfla.org" target="_blank" rel="noopener">jfla.org →</a></div>
</div>
<div class="cta-band mt"><div><h2>Ready to sign up?</h2><p>Registration is handled through UltraCamp.</p></div><a class="btn" href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Register now</a></div>
</div></section>
""")

# ---------------- TOUR ----------------
page("tour.html", "Book a Tour | Silver Gan Israel Day Camp",
 "Schedule a visit to our 11-acre campus in Huntington Beach.",
 hero("Book a Tour", "Come see the campus, the pools and the fields, and meet the people who make summer happen.", "tour") + f"""
<section><div class="wrap grid two">
<form class="site-form" data-form="Tours" data-thanks="Thanks! We'll call or email you to confirm your tour.">
{HONEYPOT}
<div class="row-2">
<div class="field"><label for="t-name">Parent name</label><input id="t-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="t-phone">Phone</label><input id="t-phone" name="phone" type="tel" required autocomplete="tel"></div>
</div>
<div class="field"><label for="t-email">Email</label><input id="t-email" name="email" type="email" required autocomplete="email" pattern="[^@ ]+@[^@ ]+[.][^@ ]+" title="Please enter a full email address, like name@example.com"></div>
<div class="row-2">
<div class="field"><label for="t-kids">Number of children</label><input id="t-kids" name="children" type="text"></div>
<div class="field"><label for="t-grades">Grades entering</label><input id="t-grades" name="grades" type="text" placeholder="e.g. K and 3rd"></div>
</div>
<div class="row-2">
<div class="field"><label for="t-day">Preferred day &amp; time</label><input id="t-day" name="preferred_time" type="text" required></div>
<div class="field"><label for="t-alt">Alternate day &amp; time</label><input id="t-alt" name="alternate_time" type="text"></div>
</div>
<div class="field"><label for="t-heard">Where did you hear about us?</label>
<select id="t-heard" name="heard_about"><option value="">Choose one</option><option>Friend or family</option><option>Hebrew Academy</option><option>Calendar or mailing</option><option>Google / online</option><option>Social media</option><option>Other</option></select></div>
<button class="btn" type="submit">Request a tour</button>
{STATUS}
</form>
<div>
<div class="card top-sun"><h3>Where we are</h3><p>14401 Willow Lane<br>Huntington Beach, CA 92647</p><p class="muted">Near the 405 and 22 freeways, on the Hebrew Academy campus.</p></div>
<div class="card top-sky mt"><h3>Prefer to call?</h3><p><a href="tel:+19493815610">949.381.5610</a></p></div>
</div>
</div></section>
""", forms=True)

# ---------------- STAFF ----------------
wk = "".join(f'<label><input type="checkbox" name="weeks" value="{w}"> {w} ({d.split(" – ")[0]})</label>' for w,d in weeks)
skills = ["Swimming / lifeguard","Sports","Arts & crafts","Music","Drama","Science / STEM","Photography","Cooking / baking","Gymnastics / dance","Archery","First aid / CPR","Office / admin"]
sk = "".join(f'<label><input type="checkbox" name="skills" value="{s}"> {s}</label>' for s in skills)
page("staff.html", "Join Our Staff | Silver Gan Israel Day Camp",
 "Apply to be a counselor or specialist at Silver Gan Israel for summer 2027.",
 hero("Join Our Staff", "Spend an amazing summer in sunny California as a counselor or specialist at Silver Gan Israel.", "staff") + f"""
<section><div class="wrap grid two" style="align-items:start">
<div>
<h2>Why work at SGI?</h2>
<p data-text="staff.why">Our counselors are role models: positive, upbeat and proud of who they are. You'll lead a group of campers, work alongside coaches and specialists, and be part of a warm team on an 11-acre campus in Huntington Beach.</p>
<ul class="check">
<li>8-week season: June 21 – August 13, 2027</li>
<li>Counselor and specialist positions</li>
<li>Pre-camp training before campers arrive</li>
<li>A team that feels like family</li>
</ul>
<div class="note mt">After you apply, we'll reach out about the next step and set up an interview.</div>
</div>
<div class="card top-sun">
<h3>Ready to apply?</h3>
<p>The application opens in a new tab. If you sign in to Google, your answers are saved as you go.</p>
<p><a class="btn" href="https://docs.google.com/forms/d/1aV2-PH0U5DZzSpDVyiVWHGdBY5-_onEY61Qbxes5rAU/viewform" target="_blank" rel="noopener">Start my application</a></p>
<p class="muted" style="margin:0">Positions: counselor, junior counselor, head counselor, director's assistant, kitchen manager and more.</p>
</div>
</div></section>

<section class="tint"><div class="wrap">
<div class="section-head"><span class="eyebrow">The adventure starts here</span><h2>Your summer as a counselor</h2><p>Every summer, about 20 counselors from around the world come to Huntington Beach for a summer of shlichus. They come to give, and leave with friendships and memories they'll carry for years.</p></div>
<div class="grid three">
<div class="card top-sun"><h3>Who can apply</h3><p><b>Counselors:</b> girls entering 10th grade and up.</p><p><b>Head staff:</b> seminary age and up.</p><p style="margin:0">You're welcome to apply with friends. Each girl is considered on her own.</p></div>
<div class="card top-sky"><h3>Dates</h3><p>Camp runs Monday, June 21 to Friday, August 13, 2027.</p><p style="margin:0">Counselors arrive Friday morning, June 18, for staff training.</p></div>
<div class="card top-grass"><h3>Stipend &amp; extras</h3><p>Counselors here for the whole summer receive an $800 stipend.</p><p style="margin:0">Paid extras are available, such as morning daycare (about $600) or bus monitor (about $1,200).</p></div>
<div class="card top-sun"><h3>Camp days</h3><p style="margin:0">Monday through Friday. Each counselor has her own bunk, and most have a co-counselor.</p></div>
<div class="card top-sky"><h3>Living</h3><p style="margin:0">Rooms on a closed campus, set up so everyone rooms with a friend. Linens, weekly laundry and a cleaning crew are provided. Lunch and dinner are served, and breakfast foods are kept stocked.</p></div>
<div class="card top-grass"><h3>Travel</h3><p style="margin:0">We book and pay for your flight, cover your first checked bag, and pick you up at the airport.</p></div>
<div class="card top-sun"><h3>Shabbos</h3><p style="margin:0">Most Shabbosim are on campus, together with local shluchim and guests.</p></div>
<div class="card top-sky"><h3>Counselor trips</h3><p style="margin:0">Trips just for counselors during the summer, such as amusement parks, bowling, hikes and shopping.</p></div>
</div>
</div></section>

<section><div class="wrap grid two" style="align-items:start">
<div>
<h2>How to apply</h2>
<ol class="steps">
<li><b>Fill out the application.</b> It takes about 10 minutes. Have the phone numbers of three references ready. We hire on a rolling basis until all positions are filled, so apply early.</li>
<li><b>A camp director reviews it.</b> If we'd like to move forward, we'll send you a few short questions and set up an interview on Zoom or Google Meet, or in person if you're local.</li>
<li><b>We call your references:</b> the head counselor or director at your last camp, a teacher, and someone who has seen you living or working with other girls.</li>
<li><b>We get back to you,</b> usually within a week, often sooner.</li>
</ol>
<p><a class="btn" href="https://docs.google.com/forms/d/1aV2-PH0U5DZzSpDVyiVWHGdBY5-_onEY61Qbxes5rAU/viewform" target="_blank" rel="noopener">Start my application</a></p>
</div>
<div>
<h2>Questions girls ask</h2>
<details class="faq"><summary>Can I come for only part of the summer?</summary><p>Priority goes to counselors who can be here for the whole summer, including staff training. If you can only come for part of it, you can still apply and tell us which weeks, but those decisions take longer and are more competitive.</p></details>
<details class="faq"><summary>What if my friends and I aren't all accepted?</summary><p>The application asks whether you'd still come. Answer honestly; it helps us plan.</p></details>
<details class="faq"><summary>What do I need to bring?</summary><p>Once you're hired, we'll send you everything you need to know: packing, dress code, travel and forms.</p></details>
<details class="faq"><summary>I'm hired. Where is the paperwork?</summary><p>See the <a href="staff-forms.html">staff paperwork page</a>.</p></details>
<p class="mt">Still have questions? Call or WhatsApp the camp office at <a href="tel:+19493815610">949.381.5610</a>, or email <a href="mailto:sender@campsgi.com">sender@campsgi.com</a>.</p>
</div>
</div></section>
""", forms=False)

# ---------------- CONTACT ----------------
page("contact.html", "Contact | Silver Gan Israel Day Camp",
 "Call, visit or send us a message.",
 hero("Contact Us", "Questions about registration, buses, lunch or anything else? We're happy to help.", "contact") + f"""
<section><div class="wrap grid two">
<div>
<div class="card top-sun"><h3>Call</h3><p><a href="tel:+19493815610">949.381.5610</a></p></div>
<div class="card top-sky mt"><h3>Visit</h3><p>14401 Willow Lane<br>Huntington Beach, CA 92647</p></div>
<div class="card top-grass mt"><h3>Families</h3><p><a href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Register or log in to your account →</a></p></div>
</div>
<form class="site-form" data-form="Messages" data-thanks="Thanks! We got your message and will get back to you soon.">
{HONEYPOT}
<div class="row-2">
<div class="field"><label for="c-name">Name</label><input id="c-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="c-topic">Topic</label><select id="c-topic" name="topic"><option>General question</option><option>Registration</option><option>Buses</option><option>Lunch</option><option>Scholarships</option><option>Donations</option></select></div>
<div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" required></textarea></div>
<button class="btn" type="submit">Send message</button>
{STATUS}
</form>
</div></section>
""", forms=True)

# ---------------- PRIVACY ----------------
page("privacy.html", "Privacy | Silver Gan Israel Day Camp", "How we handle information you send through this website.",
 hero("Privacy", "Plain-language notes on what this website collects and why.", "privacy") + """
<section><div class="wrap" style="max-width:780px">
<h2>What we collect</h2>
<p>Only what you type into our forms: tour requests, messages and staff applications. We do not ask for Social Security numbers, bank details or passwords on this site. Camper registration and payments happen on UltraCamp, which has its own privacy policy.</p>
<h2>Who sees it</h2>
<p>Form answers go to a private spreadsheet that only camp staff can open. We use them to answer you, schedule tours and review applications. We don't sell or share your information.</p>
<h2>Facebook photos</h2>
<p>Our Photos page shows posts from our Facebook page. When you open it, Facebook may receive information such as your device and internet address, under its own privacy policy.</p>
<h2>Emails</h2>
<p>If you apply to join our staff, we'll send you an automatic email about next steps.</p>
<h2>Deleting your information</h2>
<p>To ask us to delete what you sent, call 949.381.5610 or send a message through our contact page, and we'll take care of it.</p>
</div></section>
""")

# ---------------- 404 ----------------
page("404.html", "Page not found | Silver Gan Israel", "Page not found.", """
<script src="js/redirects.js?v=""" + VER + """"></script>
<section class="page-hero"><div class="wrap center"><h1>Oops! This page went on a field trip.</h1><p style="margin:10px auto 0">We couldn't find what you were looking for.</p></div></section>
<section><div class="wrap center"><a class="btn" href="index.html">Back to home</a></div></section>
""", noindex=True)
print("ok")

# ---------------- SONGS ----------------
def stanza(lines, label=None):
    lab = f'<span class="tag">{label}</span>' if label else ''
    return '<div class="stanza">' + lab + '<p>' + '<br>'.join(lines) + '</p></div>'
CHORUS = ["Spending my days at SGI,","Where my Jewish spark ignites,","Where campers and counselors build a bond so tight,","Laughing, learning, playing,","Singing songs all summer through,","SGI instills in me","My pride that I'm a Jew!"]
theme = "\n".join([
 stanza(CHORUS,"Chorus"),
 stanza(["I learn about the Torah and its mitzvos","While we are playing, having fun","I know that I can grow and be a super Jew","Oh how I'll miss this when the summer's done."]),
 stanza(["I look up to my counselors and admire","I hope that I can be like them one day","The way they walk and talk and act and care for me,","A role model so perfect they portray"]),
 '<p class="chorus-note">Chorus</p>',
 stanza(["Oh SGI, I am so safe and happy here,","An atmosphere so nurturing and warm,","So many smiling faces everywhere I turn,","Lifelong friendships here, I know I'll form"]),
 stanza(["Shabbos parties, lineup, learning prayers,","Challah baking Fridays are the best,","Swimming, Shabbatons, overnights and shows,","Here at SGI we never rest"]),
 '<p class="chorus-note">Chorus (2x)</p>',
 stanza(["Camp SGI, spirit soaring high,","Making memories with laughter and fun","Though summer does end, it will stay with me all year,","Oh SGI, my heart you have won"]),
 '<p class="chorus-note">Chorus</p>',
 stanza(["Spending my days at SGI,","Full of Jewish fun and friends,","Every day I come to camp I wish it never ends,","My summers here I cherish","And back here each year we flock","For a truly amazing summer,","SGI Rocks!"],"Finale"),
])
page("songs.html", "Camp Songs | Silver Gan Israel Day Camp",
 "Listen to the SGI camp songs and sing along with the lyrics.",
 hero("Camp Songs", "Sing along all year! Press play and follow the words.", "songs") + f"""
<section><div class="wrap song-wrap">
<div class="song">
<h2>Spending My Days at SGI</h2>
<p class="muted">The SGI theme song</p>
<iframe class="spotify" src="https://open.spotify.com/embed/track/2jW30hG5n5S4bvmCxqIYvM" height="152" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" title="Spending My Days at SGI on Spotify"></iframe>
<div class="lyrics">
{theme}
</div>
</div>
<div class="song">
<h2>SGI Charasho</h2>
<iframe class="spotify" src="https://open.spotify.com/embed/track/3JQjK6fkSeeF1FZs2kAIS6" height="152" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" title="SGI Charasho on Spotify"></iframe>
<p class="muted">Lyrics coming soon.</p>
</div>
<h2 class="mt">More camp songs</h2>
<details class="faq song-more"><summary>SGI-Tunes <small>· A past camp theme song</small></summary><div class="song-words">
<div class="stanza"><p>Take your iPods, take your headphones,<br>Power on, and then press play,<br>The time has come, to have much fun,<br>A perfect summer day.<br>We get together every summer,<br>Singing, cheering, learning, too,<br>Rewind and stop, we'll reach the top,<br>With SGI-Tunes.</p></div>
<div class="stanza"><span class="tag">Chorus</span><p>Tune into… Being Jewish!<br>What's our purpose? Bring Moshiach here now!<br>With our bunk (scream bunk name)<br>And our simcha, we're sure to show you how.</p></div>
<div class="stanza"><p>Tune into being Jewish,<br>With tracks and artists, we'll go far,<br>Let's start today and change the world,<br>And show them who we are.<br>The Torah's here to be our manual,<br>Hashem's the artist of the song,<br>SGI, we're flying high,<br>This camp's where we belong…</p></div>
</div></details>
<details class="faq song-more"><summary>Super Hero <small>· Camp theme song, 2008</small></summary><div class="song-words">
<div class="stanza"><p>Oh I'm proud to be a Jew,<br>And a super hero too,<br>Like Moshe and Aaron in their day.<br>I'm so glad that I can sing,<br>About David our King,<br>And Queen Esther,<br>Who followed in their way.</p></div>
<div class="stanza"><p>Love your fellow Jew and,<br>Study Torah too,<br>Say your blessings before you eat,<br>Never give up and pray to Hashem,<br>Sing to the super hero beat!</p></div>
</div></details>
<details class="faq song-more"><summary>Be a Winner! <small>· A past camp theme song</small></summary><div class="song-words">
<div class="stanza"><p>Gan Izzy do you want a clue?<br>Guess who's skipping through?<br>Spin the wheel and roll the die,<br>This summer we'll be scoring high.<br>With trust in G-d we will not fail,<br>With strength we will prevail!</p></div>
<div class="stanza"><p>Mitzvahs make our total grow,<br>We'll move up and pass go.<br>Here at Gan Izzy we recharge our soul,<br>We'll hit the target and reach our goal.<br>Carefully read Torah's manual pages,<br>This game of life is great for all ages.<br>Don't take a risk and get into trouble,<br>Play for good deeds, and your points will double.<br>With this strategy we'll win this race,<br>Celebrated champions in 1st place.</p></div>
<div class="stanza"><p>So sorry Galus step aside,<br>Gan Izzy's coming in full stride.<br>Towards Moshiach it's rush hour,<br>We'll beat the clock with all our power.<br>We're charging down the finish line,<br>And won't head into overtime.</p></div>
</div></details>
<details class="faq song-more"><summary>Who Knows One? <small>· Traditional</small></summary><div class="song-words">
<div class="stanza"><p>Who knows one? I know one!<br>One is Hashem, one is Hashem, one is Hashem<br>In the heavens and the earth.<br>Two are the luchos that Moshe brought<br>Three are the fathers<br>Four are the mothers<br>Five are the books of the Torah<br>Six are the books of the Mishna<br>Seven are the days of the week<br>Eight are the days before a bris<br>Nine are the months before a baby's born<br>Ten are the Aseres Hadibros<br>Eleven are the stars in Yosef's dream<br>Twelve are the tribes of Yisroel<br>Thirteen are the midos of Hashem</p></div>
</div></details>
<p class="center mt"><a class="btn navy" href="https://open.spotify.com/artist/1WUBjbimWPBFjERvdsr9ei" target="_blank" rel="noopener">Follow Camp SGI on Spotify</a></p>
</div></section>
""")

# ---------------- FAQ ----------------
FAQ = [
 ("Registration & tuition", [
  ("How do I register?", 'Registration is online through UltraCamp. <a href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Register or log in here</a>.'),
  ("How much does camp cost?", 'We use a voluntary three-tier tuition on the honor system. Tier I is $435 a week, Tier II is $350 a week, and Tier III is subsidized. Every child gets the exact same camp experience. See <a href="pricing.html">Tuition</a> for details.'),
  ("Are there discounts?", "Yes. Early-bird registration gets 5% off, and siblings get 5% (2nd child), 15% (3rd child) and 30% (4th child). Discounts apply automatically at checkout with a minimum of 3 weeks."),
  ("Is there financial help?", 'Yes. We offer our own SGI scholarships, and families may also qualify for outside grants like Passport to Jewish Life and the Jewish Long Beach grant. See <a href="pricing.html">Tuition</a> for links.'),
  ("What's included in tuition?", "All trips, activities, programming and specialists. Busing, lunch and extended care are extra."),
 ]),
 ("Dates & daily schedule", [
  ("When is camp?", 'Summer 2027 runs 8 weeks, from June 21 to August 13. See <a href="dates.html">Dates &amp; Hours</a> for each week.'),
  ("What are the hours?", "Drop-off is 8:55 to 9:15 AM, the camp day runs 9:15 AM to 3:30 PM, and pick-up is 3:30 to 3:50 PM."),
  ("Do you have extended care?", "Yes. Morning extended care is 7:30 to 8:55 AM and afternoon extended care is 3:50 to 5:30 PM. Each session is $8 if you reserve it by 12:00 PM the Friday before, or $12 if it isn't reserved."),
  ("Do I have to sign up for the whole summer?", "No. Enrollment is weekly, with a two-week minimum."),
 ]),
 ("Groups & activities", [
  ("What ages do you take?", "Campers entering kindergarten through 8th grade. L'il Giants are entering K–1st, Explorers are entering 2nd–3rd, and Sabras (girls) and Maccabees (boys) are entering 4th–8th."),
  ("Do you take preschoolers?", 'We don\'t, but the <a href="https://hebrewacademypreschool.org" target="_blank" rel="noopener">Hebrew Academy Preschool</a> runs its own Kiddy Camp on the same campus, so siblings can be dropped off in one place.'),
  ("Do you go on trips?", "Yes, and all trips are included in tuition. Younger groups often travel together, and older groups take longer trips and overnights. Campers wear their camp shirt on trip days."),
  ("Is swimming safe?", "Our covered Junior Olympic-size pool and wader pool have easy-to-get-into, 90-degree water, with certified lifeguards on duty."),
  ("Do we need to be religious or Jewish to attend?", "Children from every Jewish background are welcome, whatever their level of observance, and everyone gets the same warm, fun camp experience."),
 ]),
 ("Buses, lunch & more", [
  ("Is there a bus?", 'Yes. Busing is $6 per segment, with a maximum of $42 a week. See the <a href="transportation.html">stops and times</a>. Before the summer, please watch our <a href="https://www.youtube.com/watch?v=bxydNkgoMmc" target="_blank" rel="noopener">bus safety video</a> with your camper.'),
  ("What about lunch?", "You can buy a kosher, catered lunch for $6 a day if you pre-order, or $7 day-of. See the <a href='lunch.html'>menu</a>. Or send lunch from home: it should be non-perishable, ready to eat, and dairy or pareve. No meat and no peanut products, please. We can't heat or refrigerate lunches, so use a disposable bag labeled with your child's full name, and no glass."),
  ("Is camp peanut-free?", "We are a peanut-sensitive camp. Please don't send peanuts or peanut products (tree nuts are fine), including foods labeled \"may contain peanuts\" or \"processed in a facility\" with peanuts. We work hard to keep camp safe, but we can't guarantee a completely peanut-free environment, and we remind campers not to share food."),
  ("Can my child bring a phone?", "Please leave phones, electronics, toys, games and trading cards at home. Phones used during camp are held in the office and returned to parents. If you need to reach your child, call the office."),
   ("What should my child bring each day?", "A bathing suit and towel (swimsuits can stay at camp for the week), a refillable water bottle, a hat, and closed-toe shoes or sneakers with socks. Socks are required for the Inflat-O-Zone. Please put sunscreen on at home, and label everything with your child's name."),
  ("What if my child is sick?", "Campers with a fever or vomiting need to be picked up. Please let us know about anything contagious; a doctor's note is needed to come back. Our counselors are CPR and First Aid certified."),
  ("Can camp give my child medication?", "Yes. Bring medication to the office in a labeled zip-top bag with your doctor's dosing instructions, and we'll store it safely and give it as directed. EpiPens and inhalers stay with your child's counselor all day."),
  ("Who can pick up my child?", "You, or anyone on your authorized pick-up list in your UltraCamp account. If you need to pick up early, call the office ahead so your child is ready."),
  ("Can we celebrate a birthday at camp?", "Yes! Let us know in advance. Cupcakes can be ordered through the office a week ahead, and goodie bags are welcome as long as they have no food."),
  ("Where can I buy camp shirts and gear?", 'Shirts, caps, water bottles and more are in our <a href="https://www.ultracamp.com/store/productCategories.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">online camp store</a>.'),
  ("Is there a parent handbook?", 'Yes. Read the <a href="handbook.html">Parent Handbook</a> for drop-off, emergencies, behavior, bus rules and more.'),
  ("What is your refund policy?", "There are no refunds for missed days. Changes made less than a week before a session begins forfeit the charges, unless it's due to illness with a doctor's note."),
  ("Is the camp accredited?", 'Yes, we are accredited by the American Camp Association. <a href="about.html#accreditation">Learn more</a>.'),
  ("Can I visit before signing up?", 'Absolutely. <a href="tour.html">Book a tour</a> and we\'ll show you around.'),
  ("I have another question.", 'Call us at <a href="tel:+19493815610">949.381.5610</a>, email <a href="mailto:office@campsgi.com">office@campsgi.com</a>, or <a href="contact.html">send us a message</a>.'),
 ]),
]
faq_html = ""
for sec, qs in FAQ:
    faq_html += f'<h2 class="faq-sec">{sec}</h2>\n'
    for q, a in qs:
        faq_html += f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>\n'
page("faq.html", "FAQ | Silver Gan Israel Day Camp",
 "Answers to common questions about registration, hours, buses, lunch, trips and more at Silver Gan Israel Day Camp.",
 hero("Frequently Asked Questions", "Quick answers to the questions parents ask us most.", "faq") + f"""
<section><div class="wrap" style="max-width:820px">
{faq_html}
</div></section>
""")

# ---------------- FAMILY & SUPPORT PAGES ----------------
page("transportation.html", "Bus Stops & Times | Silver Gan Israel Day Camp",
 "Silver Gan Israel bus stops in Long Beach, Los Cerritos, Laguna Hills and Irvine, with pick-up and drop-off times.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="bus.title">Bus Stops &amp; Times</h1>
<p data-text="bus.intro">Four stops around Orange County and Long Beach.</p>
</div></section>

<section><div class="wrap">
<table><thead><tr><th>Stop</th><th>Morning pick-up</th><th>Afternoon drop-off</th></tr></thead><tbody>
<tr><td><b>Laguna Hills / Mission Viejo</b><br>5 Freeway and El Toro Road, behind Total Wine<br>24001 El Toro Rd, Laguna Hills, CA 92653</td><td><b>8:20&nbsp;AM</b></td><td><b>4:38&nbsp;PM</b></td></tr>
<tr><td><b>Long Beach / Los Cerritos</b><br>4030 Locust Ave, Long Beach, CA 90807</td><td><b>8:40&nbsp;AM</b></td><td><b>4:30&nbsp;PM</b></td></tr>
<tr><td><b>Irvine</b><br>Chabad of Irvine<br>5010 Barranca Pkwy, Irvine, CA 92604</td><td><b>8:45&nbsp;AM</b></td><td><b>4:18&nbsp;PM</b></td></tr>
<tr><td><b>Long Beach</b><br>Alpert Jewish Community Center, parking lot entrance<br>3801 East Willow St, Long Beach, CA 90815</td><td><b>9:00&nbsp;AM</b></td><td><b>4:10&nbsp;PM</b></td></tr>
</tbody></table>
<p class="note mt">Busing is $6 per segment, with a maximum of $42 a week.</p>
</div></section>

<section class="tint"><div class="wrap grid two">
<div class="card top-sun"><h3>In the morning</h3><p>Please arrive on time and walk your child to the bus, so it can leave on schedule. Running late? Catch the next stop or bring your child straight to camp.</p></div>
<div class="card top-sky"><h3>In the afternoon</h3><p>Please be at the stop on time and walk to the door of the bus to get your child. The driver can't leave a child without a responsible adult and must continue on the route.</p></div>
</div>
<div class="wrap"><p class="mt">Before the summer, please watch our <a href="https://www.youtube.com/watch?v=bxydNkgoMmc" target="_blank" rel="noopener">bus safety video</a> with your camper. Questions? Call <a href="tel:+19493815610">949.381.5610</a>.</p></div>
</section>
""")

page("lunch.html", "Lunch Menu | Silver Gan Israel Day Camp",
 "The weekly kosher lunch menu at Silver Gan Israel Day Camp, with prices and what to send from home.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="lunch.title">Lunch Menu</h1>
<p data-text="lunch.intro">Kosher, catered lunch every day, or bring your own.</p>
</div></section>

<section><div class="wrap grid two" style="align-items:start">
<div>
<h2>This summer's menu</h2>
<table><thead><tr><th>Day</th><th>Lunch</th></tr></thead><tbody>
<tr><td><b>Monday</b></td><td>Baked ziti</td></tr>
<tr><td><b>Tuesday</b></td><td>Hamburger and fries*</td></tr>
<tr><td><b>Wednesday</b></td><td>Grilled cheese sandwich</td></tr>
<tr><td><b>Thursday</b></td><td>Pasta with meat sauce* and garlic bread</td></tr>
<tr><td><b>Friday</b></td><td>Pizza</td></tr>
</tbody></table>
<p class="mt">Every lunch comes with a vegetable, fruit and water.</p>
<p class="muted">Vegetables may be baby carrots, cucumbers, olives, celery, lettuce or tomato. Fruit may be oranges, pineapple, apples, peaches, pears, grapes or berries.</p>
<div class="note"><b>*During the Nine Days</b> (August 4 – 12, 2027) lunches have no meat. On Tuesday, August 10, veggie burgers replace hamburgers. On Thursday, August 5 and 12, the pasta sauce has no meat.</div>
</div>
<div>
<div class="card top-sun"><h3>Buying lunch</h3><ul class="check"><li>$6 a day if you order ahead</li><li>$7 on the same day</li></ul><p class="mt"><a class="btn" href="https://www.ultracamp.com/clientlogin.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Order in UltraCamp</a></p></div>
<div class="card top-sky mt"><h3>Bringing lunch</h3><p>Send a ready-to-eat, non-perishable lunch that is dairy or pareve, in a disposable bag labeled with your child's full name. No meat, no peanut products and no glass, please. We can't heat or refrigerate lunches.</p></div>
<div class="card top-grass mt"><h3>Food allergies</h3><p>We are a peanut-sensitive camp. Please list any allergy or special diet on your child's health history form.</p></div>
</div>
</div></section>
""")

page("handbook.html", "Parent Handbook | Silver Gan Israel Day Camp",
 "The Silver Gan Israel parent handbook: drop-off and pick-up, emergencies, buses, behavior, clothing, medication and more.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="handbook.title">Parent Handbook</h1>
<p data-text="handbook.intro">How camp works, from drop-off to pick-up. Please read it before the first day.</p>
</div></section>

<section><div class="wrap" style="max-width:820px">
<h2 class="faq-sec">Drop-off &amp; pick-up</h2>
<details class="faq"><summary>Morning drop-off</summary><p>Drop-off is 8:55 to 9:15 AM at the front of campus. Look for the "Enter here" sign. Please stay in your car and don't park in the roundabout. Your child gets out in front of the lobby and checks in, and staff can walk campers to their groups.</p></details>
<details class="faq"><summary>If you arrive late</summary><p>Come to the main office. We'll check your child in and bring them to their group.</p></details>
<details class="faq"><summary>Afternoon pick-up</summary><p>Pick-up is 3:30 to 3:50 PM. Campers who haven't been picked up by then go to afternoon extended care, and your account is charged. If your child needs extra time to come out, we may ask you to circle around so the line keeps moving.</p></details>
<details class="faq"><summary>Coming onto campus</summary><p>Parents and visitors park in the larger, north parking lot and walk to the office to check in. Please call the office before you come, and be ready to say who you are. If you need to talk with us during drop-off or pick-up, please park and come in.</p></details>
<details class="faq"><summary>Who can pick up</summary><p>You, or anyone on the authorized pick-up list in your UltraCamp account. Please add anyone else to that list ahead of time.</p></details>
<details class="faq"><summary>Picking up early</summary><p>Tell the office ahead of time, and call again when you are a few minutes away. We'll have your child ready at the front office.</p></details>
<h2 class="faq-sec">Safety &amp; health</h2>
<details class="faq"><summary>Emergencies</summary><p>If a child needs more than basic first aid, we call the parents right away, and then the emergency contact on file. Our counselors are CPR and First Aid certified. After any significant injury or incident, the office lets parents know.</p></details>
<details class="faq"><summary>Sick campers</summary><p>We'll ask you to pick up your child for a fever, vomiting, or if our medical staff think it's needed. Please tell us about anything contagious. A doctor's note is needed to come back.</p></details>
<details class="faq"><summary>Medication</summary><p>Bring medication to the office in a labeled zip-top bag with your doctor's dosing instructions. We keep it locked and give it as directed. EpiPens and inhalers stay with your child's counselor all day.</p></details>
<details class="faq"><summary>Swimming &amp; water park</summary><p>Campers swim a few times a week in our covered pools, with certified lifeguards, and staff keep campers in sight at all times. They usually enjoy the water park twice a week.</p></details>
<details class="faq"><summary>Not allowed at camp</summary><p>Weapons, alcohol and drugs are not allowed at camp or on the property, and are grounds for immediate dismissal. Animals are not allowed on campus, except service animals and animals brought in for shows.</p></details>
<h2 class="faq-sec">Behavior</h2>
<details class="faq"><summary>How we treat each other</summary><p>We expect respect, cooperation and courtesy between campers and staff. If a camper is disruptive or disrespectful, they may sit out of activities or we may ask you to pick them up. If it continues, we may need to reconsider their place at camp.</p></details>
<details class="faq"><summary>Joining in</summary><p>No camper is forced to do an activity, but we encourage everyone to try everything. Campers always stay with their bunk.</p></details>
<h2 class="faq-sec">Bunks &amp; staying in touch</h2>
<details class="faq"><summary>Bunk requests</summary><p>Want your child with a certain friend? Write it in your child's reservation. We do our best, and it is much easier before the bunks are set.</p></details>
<details class="faq"><summary>Talking with a counselor</summary><p>Counselors are with the children all day, so they can't take calls. Leave a message at the office, or speak with a camp director.</p></details>
<details class="faq"><summary>Reaching us</summary><p>Call <a href="tel:+19493815610">949.381.5610</a> or email <a href="mailto:office@campsgi.com">office@campsgi.com</a>. In an emergency, the directors can be reached after hours at the same number.</p></details>
<h2 class="faq-sec">Buses, trips &amp; extended care</h2>
<details class="faq"><summary>Bus rules</summary><p>Please walk your child to and from the bus, and be at the stop a few minutes early. If you miss the bus, drive your child to camp or to the next stop. A child who isn't met in the afternoon goes on to the next stop, unless a responsible adult there can wait with them. To let an older child wait alone, email the office. See <a href="transportation.html">stops and times</a>.</p></details>
<details class="faq"><summary>Trips</summary><p>Trips are included in tuition. Campers wear their camp shirt, and get a security wristband before we leave. If you need to pick up early on a trip day, check with the office first.</p></details>
<details class="faq"><summary>Extended care</summary><p>Mornings 7:30 to 8:55 AM and afternoons 3:50 to 5:30 PM. Each session is $8 reserved by 12:00 PM the Friday before, or $12 if it isn't reserved.</p></details>
<h2 class="faq-sec">What to bring</h2>
<details class="faq"><summary>Clothing</summary><p>Label everything. Send closed-toe shoes or sneakers with socks, not flip-flops, sandals or Crocs. Socks are required for the Inflat-O-Zone; if your child comes without them, we'll give them a pair and add $2 to your account. A hat is a good idea every day.</p></details>
<details class="faq"><summary>Swimsuit &amp; sunscreen</summary><p>Send a bathing suit and towel daily, or leave them at camp for the week. Put sunscreen on at home and show your child how to reapply it. For younger campers, a tear-free spray works well.</p></details>
<details class="faq"><summary>Food</summary><p>Lunch and snacks should be dairy or pareve and ready to eat. No meat, no peanut products and no glass. Healthy, low-sugar snacks and a labeled, refillable water bottle are welcome. Please remind your child not to share food. See the <a href="lunch.html">lunch menu</a>.</p></details>
<details class="faq"><summary>Leave at home</summary><p>Phones, electronics, toys, games and trading cards. Phones and other devices used during camp are held and returned to parents. Camp can't be responsible for personal belongings.</p></details>
<details class="faq"><summary>Lost and found</summary><p>Labeled items are the easiest to return. If something is missing, ask the office.</p></details>
<h2 class="faq-sec">Jewish life</h2>
<details class="faq"><summary>Tzedakah</summary><p>We give a few coins to charity every day. Please send a little change with your child.</p></details>
<details class="faq"><summary>Mitzvah notes</summary><p>For younger campers, send a short note about a good deed they did, like "Sara cleaned up her toys."</p></details>
<details class="faq"><summary>How religious is camp?</summary><p>SGI is a non-judgmental place with campers from every Jewish background. Everyone shares the Jewish spirit through songs, stories, activities and projects.</p></details>
<h2 class="faq-sec">Birthdays, registration &amp; refunds</h2>
<details class="faq"><summary>Birthdays</summary><p>Let us know in advance and we'll set aside time for the group to celebrate. Cupcakes can be ordered through the office one week ahead. Goodie bags are welcome as long as they have no food.</p></details>
<details class="faq"><summary>Registration</summary><p>Enrollment is Monday to Friday, by the week, with a two-week minimum. We can add a week later only if there is room in the bunk.</p></details>
<details class="faq"><summary>Refunds</summary><p>There are no refunds for missed days. Changes made less than a week before a session begins forfeit the charges, unless it's due to illness with a doctor's note.</p></details>
</div></section>
""")

page("photos.html", "Photos | Silver Gan Israel Day Camp",
 "The latest photos from Silver Gan Israel, plus our Best of Summer albums.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="photos.title">Camp Photos</h1>
<p data-text="photos.intro">See what we're up to, and save your favorites.</p>
</div></section>

<section><div class="wrap grid two" style="align-items:start">
<div>
<h2>Latest from camp</h2>
<p>New photos show up here as we post them on Facebook. Click a photo to open it there, then save it.</p>
<div class="fb-stream"><iframe src="https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Fsilverganisrael&amp;tabs=timeline&amp;width=500&amp;height=700&amp;small_header=true&amp;adapt_container_width=true" title="Latest Silver Gan Israel posts on Facebook" width="500" height="700" loading="lazy" allow="encrypted-media; picture-in-picture; web-share" allowfullscreen></iframe></div>
<p class="muted">Don't see any photos? <a href="https://www.facebook.com/silverganisrael/photos" target="_blank" rel="noopener">Open our photos on Facebook</a>.</p>
</div>
<div>
<h2>Best of each summer</h2>
<p>Every album opens on Facebook.</p>
<div class="album-list">
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.1598126805682019" target="_blank" rel="noopener">Best of 2026</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.1284423897052313" target="_blank" rel="noopener">Best of 2025</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.992096072951765" target="_blank" rel="noopener">Best of 2024</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.796213935873314" target="_blank" rel="noopener">Best of 2023</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.547648737396503" target="_blank" rel="noopener">Best of 2022</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.10159295216676077" target="_blank" rel="noopener">Best of 2021</a>
<a class="btn navy" href="https://www.facebook.com/media/set/?set=a.10158627078991077" target="_blank" rel="noopener">Best of 2020</a>
</div>
</div>
</div></section>
""")

page("events.html", "Family Events | Silver Gan Israel Day Camp",
 "Good Night Gan Izzy counselor visits, and RSVPs for the Silver Gan Israel festival and family events.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="events.title">Family Events</h1>
<p data-text="events.intro">Ways to enjoy camp together, beyond the camp day.</p>
</div></section>

<section id="good-night"><div class="wrap grid two" style="align-items:start">
<div>
<span class="eyebrow">At your home</span>
<h2>Good Night Gan Izzy</h2>
<p>How awesome would it be for your child's counselor to come for a visit? Counselors read stories, play games, do an art project and just hang out with their camper, siblings and family.</p>
<p><a class="btn" href="mailto:chami@campsgi.com?subject=Good%20Night%20Gan%20Izzy">Ask for a visit</a></p>
<p class="muted">Email chami@campsgi.com to be put on the list. When we're visiting in your area, we'll contact you to confirm a time.</p>
</div>
<div class="card top-sun"><h3>Good to know</h3><ul class="check">
<li>For campers in kindergarten and up</li>
<li>Counselors arrive between 5:30 and 6:45 PM and stay 45 to 60 minutes</li>
<li>Two, sometimes three, counselors come to each home</li>
<li>They will have eaten, so there's no need to prepare food</li>
<li>Another adult must be home during the visit</li>
<li>Please put pets away</li>
<li>Visits happen a few times each summer, first come, first served</li>
</ul></div>
</div></section>

<section class="tint" id="rsvp"><div class="wrap">
<div class="card top-sky"><span class="tag">RSVP</span><h3>Festival &amp; family events</h3><p>Our summer festival and family events are a highlight of the year. There is no event open for RSVP right now. When the next date is set, you'll be able to RSVP here.</p><p style="margin:0">Want to be the first to know? Sign up for our newsletter at the bottom of this page.</p></div>
</div></section>
""")

page("support.html", "Support SGI | Silver Gan Israel Day Camp",
 "Join the Chai Club or give once to help every Jewish child enjoy a summer at Silver Gan Israel.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="support.title">Support SGI</h1>
<p data-text="support.intro">Your gift helps every Jewish child have a summer at camp.</p>
</div></section>

<section><div class="wrap grid two" style="align-items:start">
<div class="card top-sun" id="chai"><span class="tag">Monthly giving</span><h3>The Chai Club</h3>
<p>Our door is open to every family, whatever their affiliation, background or finances. Monthly gifts from Chai Club members help make that possible.</p>
<p>Choose any multiple of $18: $18, $36, $54, $72, $108, $180 or more. Eighteen is the number value of <em>chai</em>, the Hebrew word for life. You can raise or lower it at any time.</p>
<p>We run a lean camp and stretch every dollar, so any amount makes a real difference.</p>
<p><a class="btn" href="https://www.ultracamp.com/donations/donationintention.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Join the Chai Club</a></p>
<p class="muted" style="margin:0">On the next page, choose a recurring gift.</p></div>
<div class="card top-sky"><span class="tag">One-time gift</span><h3>Help a child come to camp</h3>
<p>Give once, in any amount, to help with scholarships and the cost of running camp.</p>
<p><a class="btn navy" href="https://www.ultracamp.com/donations/donationintention.aspx?idCamp=407&amp;campCode=sgi" target="_blank" rel="noopener">Donate</a></p></div>
</div></section>
""")

page("staff-forms.html", "Staff Paperwork | Silver Gan Israel Day Camp",
 "Paperwork for hired Silver Gan Israel staff.", """
<section class="page-hero"><div class="wrap">
<h1 data-text="staffforms.title">Staff Paperwork</h1>
<p data-text="staffforms.intro">For staff who have been hired. Not hired yet? Start with the application.</p>
</div></section>

<section><div class="wrap grid two" style="align-items:start">
<div class="card top-sun"><h3>Do these yourself</h3><ul class="check">
<li><b>Application:</b> <a href="https://docs.google.com/forms/d/1aV2-PH0U5DZzSpDVyiVWHGdBY5-_onEY61Qbxes5rAU/viewform" target="_blank" rel="noopener">2027 staff application</a>, if you haven't sent it yet</li>
<li><b>W-4:</b> <a href="https://www.irs.gov/pub/irs-pdf/fw4.pdf" target="_blank" rel="noopener">current form from the IRS</a></li>
<li><b>Fingerprints:</b> <a href="https://oag.ca.gov/fingerprints/locations" target="_blank" rel="noopener">find a Live Scan location</a>. Get the Live Scan request form from the office first. When it's required, we reimburse you once you give us the receipt.</li>
</ul></div>
<div class="card top-sky"><h3>Ask the office for these</h3><ul class="check">
<li>Health history form (no doctor needed)</li>
<li>Voluntary disclosure statement</li>
<li>Live Scan request form</li>
<li>Drug test form, only if we tell you it's needed</li>
</ul>
<p class="mt">Call <a href="tel:+19493815610">949.381.5610</a> or email <a href="mailto:office@campsgi.com">office@campsgi.com</a>. Return finished forms to the camp office, 14401 Willow Lane, Huntington Beach, CA 92647.</p></div>
</div></section>
""", noindex=True)

# ---------------- REFER ----------------
page("refer.html", "Refer a Family | Silver Gan Israel Day Camp",
 "Refer a family to Silver Gan Israel and earn a $150 camp credit when they register.",
 hero("Refer a Family", "Know a family who would love SGI? Tell them about us and we'll say thank you.", "refer") + f"""
<section><div class="wrap grid two" style="align-items:start">
<div>
<h2>How it works</h2>
<div class="card top-sun"><h3><span data-text="refer.credit">$150 camp credit</span></h3><p>For you, for each family you refer who registers for camp.</p></div>
<div class="card top-sky mt"><h3><span data-text="refer.scholarship">Up to $1,000</span> in scholarships</h3><p>Families you refer may qualify for up to $1,000 in scholarships toward their first summer.</p></div>
<div class="card top-grass mt"><h3>Win a free week of camp</h3><p data-text="refer.raffle">Every referral enters you in our raffle for a free week of camp, drawn July 15, 2027.</p></div>
<p class="muted mt">Prefer to call? Reach us at <a href="tel:+19493815610">949.381.5610</a>.</p>
</div>
<form class="site-form" data-form="Messages" data-thanks="Thank you for the referral! We'll reach out to them soon.">
{HONEYPOT}
<input type="hidden" name="topic" value="Referral">
<h3>Your information</h3>
<div class="row-2">
<div class="field"><label for="r-name">Your name</label><input id="r-name" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="r-phone">Your phone</label><input id="r-phone" name="phone" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="r-email">Your email</label><input id="r-email" name="email" type="email" required autocomplete="email"></div>
<h3 class="mt">The family you're referring</h3>
<div class="field"><label for="r-fam">Parent's name</label><input id="r-fam" name="referred_family" type="text" required></div>
<div class="row-2">
<div class="field"><label for="r-fphone">Their phone</label><input id="r-fphone" name="referred_phone" type="tel"></div>
<div class="field"><label for="r-femail">Their email</label><input id="r-femail" name="referred_email" type="email"></div>
</div>
<div class="field"><label for="r-kids">Children's grades (optional)</label><input id="r-kids" name="referred_grades" type="text" placeholder="e.g. entering 1st and 4th"></div>
<div class="field"><label for="r-msg">Anything we should know? (optional)</label><textarea id="r-msg" name="message"></textarea></div>
<button class="btn" type="submit">Send referral</button>
{STATUS}
</form>
</div></section>
""", forms=True)
