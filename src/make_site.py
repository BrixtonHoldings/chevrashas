import sys, zipfile, os
from PIL import Image, ImageOps
SRC="/home/claude/pdfimgs/"; OUT="/home/claude/site/img/"
# name: (source index, crop box or None, grayscale clipping?)
PICS={
 "beth-jacob-1922":(3,None,True),
 "ozarover-1931":(4,None,True),
 "sefer-torah-1931":(6,None,True),
 "beis-olam-1931":(7,None,True),
 "letters-patent-1932":(8,(0,80,507,880),True),
 "receipt-1932":(24,(20,20,474,470),True),
 "old-sign":(9,None,False),
 "cecil-street":(11,(10,10,803,1090),False),
 "cecil-door":(12,(10,10,790,1090),False),
 "siyum-invitation":(14,(20,90,560,880),False),
 "siyum":(15,(60,90,1590,1150),False),
 "pinkas":(16,(30,40,560,700),False),
 "aron-kodesh":(21,(85,105,705,1020),False),
 "seforim":(22,(22,30,985,660),False),
}
SIZE={}
for name,(i,box,gray) in PICS.items():
    im=Image.open(f"{SRC}img-{i:03d}.jpg")
    if box: im=im.crop(box)
    im=im.convert("L" if gray else "RGB")
    if gray: im=ImageOps.autocontrast(im,cutoff=1)
    im.thumbnail((1100,1100))
    im.save(OUT+name+".jpg",quality=80,optimize=True)
    SIZE[name]=im.size

def fig(name,cap,cls=""):
    w,h=SIZE[name]
    clip=" clip" if PICS[name][2] else ""
    return f'<figure class="fig {cls}{clip}"><img src="img/{name}.jpg" width="{w}" height="{h}" loading="lazy" alt=""><figcaption>{cap}</figcaption></figure>'

ABOUT=f'''<!-- OUR SHUL -->
<div class="page" id="p-about">
  <div class="pagehead"><div class="wrap"><div class="inner"><div class="heb" lang="he" dir="rtl">חברה ש״ס דפה טורונטו</div><h1>Our Shul</h1></div></div></div>
  <div class="wrap body">
    <p class="lede" style="margin:0">Chevra Shas of Toronto is a shul at 3545 Bathurst Street where Yidden have come to daven and learn for a hundred years.</p>
    <div class="two">
      <div class="stack">
        <section class="panel"><h2>Davening</h2><p class="pp">There are minyanim every day: weekdays, Shabbos and Yom Tov. Today's times are on the <a href="#home">Home</a> page, and the full schedule is under <a href="#times">Davening</a>.</p></section>
        <section class="panel"><h2>Daf Yomi</h2><p class="pp">Two Daf Yomi shiurim are given every day, both in Yiddish. The morning shiur, from 8:45 to 9:45 AM, is delivered by Rabbi Chaim Tzvi Margulies. The evening shiur, from 7:00 to 8:00 PM, is delivered by Rabbi Chaim Mandel.</p><p class="pp" style="margin-top:0.5rem"><strong>Today's daf:</strong> <span id="dafToday2"></span></p></section>
        <section class="panel"><h2>Mikvah</h2><p class="pp">The men's mikvah at the shul is open for daily use.</p></section>
      </div>
      <div class="figrow">
        {fig("aron-kodesh","The aron kodesh of the beis medrash.")}
        {fig("seforim","The seforim shelves of the beis medrash library.")}
      </div>
    </div>

    <div class="fleuron" aria-hidden="true">❦</div>
    <article class="story">
      <div class="jubilee">
        <img class="stamp s1" src="img/stamp-english.png" width="510" height="520" alt="The shul's English stamp: Chevra Shas of Toronto, Incorp. Chanukah 1926">
        <div class="mid">
          <img src="img/emblem-ink.png" width="863" height="279" alt="One hundred years, 5687 to 5787">
          <p>Chanukah 5687 to Chanukah 5787 &nbsp;·&nbsp; 1926 to 2026</p>
        </div>
        <img class="stamp s2" src="img/stamp-hebrew.png" width="481" height="455" alt="The shul's Hebrew stamp: founded Chanukah 5687, Toronto, Canada">
      </div>
      <p class="stampnote">The shul's own stamps, in English and in Hebrew, both carry the founding date.</p>
      <h2 class="chapter">One Hundred Years of Learning</h2>
      <p class="lede">Chevra Shas was never founded as a congregation. It began as a chevra: a circle of men bound together by a Gemara.</p>

      <h2>From Poland to Spadina</h2>
      <p>They came from the towns of Poland, from Kielce, Radom, Ostrowiec and the shtetlach around them. In the first decades of the 1900s they rebuilt their lives around Spadina Avenue and Kensington Market, building big shuls and small shtiebelach. One group among them was different: its members came together to learn.</p>

      <h2>Born in the Polishe Shul</h2>
      {fig("beth-jacob-1922","Beth Jacob, the Polishe shul at 23 Henry Street, at its opening in August 1922. Toronto newspaper, via billgladstone.ca.","right")}
      <p>The chevra first gathered in 1927 in the downstairs beis medrash of Beth Jacob, the Polishe shul at 23 Henry Street, whose rabbi was Rabbi Yehuda Leib Graubart, author of <em>Chavalim Ba'Ne'imim</em>.</p>
      <p>The Yiddish press of the day shows the chevra there. In June 1931 the Ozarover Rebbe stayed in Toronto, davened in the Chevra Shas beis medrash and held his tischen there on Shabbos. That summer the chevra brought in a new sefer Torah, donated by Reb Eliyahu Eisenberg.</p>
      <div class="figrow three">
        {fig("ozarover-1931","Zhurnal, June 19, 1931: the Ozarover Rebbe to daven at the Chevra Shas beis medrash.")}
        {fig("sefer-torah-1931","Zhurnal, August 21, 1931: a new sefer Torah, signed “Chevra Shas of Toronto.”")}
        {fig("beis-olam-1931","Zhurnal, November 11, 1931: the chevra seeks a field for a beis olam.")}
      </div>
      <p>In November 1931 a small newspaper notice announced that the chevra was looking to buy a field for a beis olam. That field became the Chevra Shas section of Bathurst Lawn Cemetery, where the chevra's families are laid to rest to this day.</p>

      <h2>Founded Chanukah 5687</h2>
      {fig("old-sign","The old sign at 3545 Bathurst Street: “Chevra Shas of Toronto, founded Chanukah 5687.”","wide")}
      <p>The shul's old sign says it plainly in Hebrew: founded Chanukah 5687, December 1926. The stamps in its seforim say the same, in English and in Hebrew.</p>
      {fig("letters-patent-1932","The Letters Patent of April 22, 1932, naming the five founders.","left small")}
      <p>On April 22, 1932, Ontario issued Letters Patent that put the chevra on the record. The founders named in it were:</p>
      <ul class="founders">
        <li>Morris Rosensweig, merchant</li>
        <li>Rafal Naiman, paperhanger</li>
        <li>David Handlar, bag dealer</li>
        <li>Fishel Brodbeker, furrier</li>
        <li>Samuel Lowsky, baker</li>
      </ul>
      <p>Their purposes were to conduct Jewish worship, to promote the study of the Talmud, to hold religious classes, and to maintain a cemetery.</p>

      <h2>A House of Study on Cecil Street</h2>
      <div class="figrow">
        {fig("cecil-street","The chevra's own building on Cecil Street, a converted house. From the shul's records.")}
        {fig("cecil-door","The sign over the door: “Chevra Shas.”")}
      </div>
      <p>By the early 1930s the chevra had a home of its own at 32 Cecil Street. It had about fifty members and was a house of study more than a house of worship, with an influence on the city's religious life far beyond its size. Its first president was M. Rosenzweig.</p>

      <h2>Rabbi Price and the Yeshiva</h2>
      <p>In 1937 the chevra invited a young scholar, Rabbi Avraham Aharon Price, who had made his way from Berlin to Paris, to come to Toronto to lead the chevra and to found a yeshiva for the city's young men.</p>
      <p>Rabbi Price later recalled, with a smile, that he was offered fifty dollars a week, more than the mayor of Toronto was earning. The chevra's class of higher learning, organized and first taught by Nachman Shemen, grew under him into a flourishing yeshiva.</p>

      <h2>North to Bathurst</h2>
      {fig("siyum-invitation","Invitation to a seudas mitzvah for the siyum and the starting again of Shas, 3545 Bathurst Street.","right small")}
      <p>In 1963 the chevra followed its families north, as Toronto's Jewish community moved up Bathurst Street. The Cecil Street building was sold in 1965, and 3545 Bathurst became home.</p>
      <p>The learning went on as before, with a seudas mitzvah for each siyum and Shas begun again.</p>
      {fig("siyum","A masechta siyum in the beis medrash, around the 1970s. The same tables, the same seforim.","wide")}

      <h2>The Sound of Torah Has Not Stopped</h2>
      {fig("pinkas","The chevra's pinkas of the beis hachaim.","left small")}
      <p>About ten years ago, most of the old members had moved on or passed away, and the shul was in danger of closing. Then a few young families who had moved into the area decided to give it new life.</p>
      <p>To this day the sound of davening and Torah is heard within its walls, with shiurim and davening throughout the year. It was never the biggest shul in Toronto. It was simply the place where Yidden came to learn. It still is.</p>
      <p class="lede" style="clear:both">May it continue for the next hundred years, until Mashiach.</p>
    </article>
  </div>
</div>

'''
STRIP=f'''
  <section class="archive"><div class="wrap">
    <h2><span>From the Shul's Archive</span></h2>
    <div class="strip">
      <a href="#about">{fig("old-sign","The old sign: founded Chanukah 5687")}</a>
      <a href="#about">{fig("cecil-street","The house of study on Cecil Street")}</a>
      <a href="#about">{fig("siyum","A siyum in the beis medrash")}</a>
      <a href="#about">{fig("aron-kodesh","The aron kodesh")}</a>
    </div>
  </div></section>
'''
CSS='''
/* Pictures: mounted prints and newspaper clippings */
.fig { margin: 0; }
.fig img { display: block; width: 100%; height: auto; background: #fffaf0; padding: 6px; border: 1px solid var(--ink); box-shadow: 3px 3px 0 rgba(28, 22, 16, .35); filter: sepia(.28) contrast(1.03); }
.fig.clip img { filter: sepia(.45); mix-blend-mode: multiply; background: #f3e7c9; }
.fig figcaption { font-size: 0.88rem; font-style: italic; color: var(--faded); margin-top: 0.4rem; text-align: center; text-wrap: balance; }
.figrow { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; align-items: start; margin: 1rem 0; }
.two > .figrow { margin: 0; }
.pp { margin: 0; }
.jubilee { text-align: center; margin: 0.4rem 0 0.2rem; display: grid; grid-template-columns: 1fr 1fr; grid-template-areas: 'mid mid' 's1 s2'; gap: 1rem; align-items: center; justify-items: center; }
.jubilee .mid { grid-area: mid; min-width: 0; }
.jubilee .mid img { display: block; width: 26rem; max-width: 100%; height: auto; margin: 0 auto; }
.jubilee .stamp { display: block; width: 8.5rem; height: auto; opacity: .9; }
.jubilee .s1 { grid-area: s1; transform: rotate(-7deg); }
.jubilee .s2 { grid-area: s2; transform: rotate(6deg); }
.story p.stampnote { text-align: center; font-size: 0.9rem; color: var(--faded); margin: 0.6rem 0 0; }
.jubilee p { font-family: var(--font-caps); text-transform: uppercase; letter-spacing: 0.14em; font-size: 0.85rem; font-weight: 600; color: var(--wine); margin: 0.5rem 0 0; }
.times.daf { margin-top: 0.2rem; }
.times.daf dd { font-size: 1rem; }
.times.daf .heb, #dafToday .heb, #dafToday2 .heb { color: var(--wine); margin-left: 0.4rem; }
#dafToday { white-space: nowrap; }
.story { max-width: 50rem; margin: 0 auto; font-size: 1.1rem; }
.story::after { content: ""; display: block; clear: both; }
.story p, .story ul { margin: 0 0 0.8rem; }
.story h2 { font-size: 1.3rem; color: var(--wine); margin: 1.4rem 0 0.6rem; clear: both; }
.story h2.chapter { font-family: var(--font-display); letter-spacing: 0.01em; color: var(--ink); font-size: 2rem; text-align: center; margin-top: 0.4rem; }
.story .fig { margin: 0.3rem 0 1rem; }
.story .figrow { clear: both; }
.story .fig.wide { margin: 1rem auto; max-width: 40rem; clear: both; }
.story .fig.small { max-width: 15rem; margin-left: auto; margin-right: auto; }
.archive { padding: 0 0 1.6rem; }
.archive h2 { text-align: center; font-size: 1.25rem; display: flex; align-items: center; gap: 0.8rem; margin-bottom: 0.9rem; }
.archive h2::before, .archive h2::after { content: ""; flex: 1; border-top: 3px double var(--ink); }
.strip { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; align-items: start; }
.strip a { text-decoration: none; display: block; }
.strip .fig img { aspect-ratio: 4 / 3; object-fit: cover; }
.tile { position: relative; }
.tile .tag { position: absolute; top: 0.45rem; right: 0.7rem; font-family: var(--font-heb); font-weight: 700; font-size: 1.15rem; color: var(--brass); }
/* Type: Lora for headings and numerals, Source Sans 3 for text and small capitals-style labels */
h1, h2, h3, .story h2.chapter, .hero h1 { font-family: var(--font-display); font-weight: 600; letter-spacing: 0; }
.hero h1 { font-weight: 700; }
.lede, .hero p { font-family: var(--font-display); font-weight: 500; }
.big { font-weight: 700; }
.topbar, nav a, .btn, button, .eyebrow, .hebdate, .special, .pair .label, .tile .more, .parsha span, thead th, .foot, .big small { text-transform: uppercase; font-weight: 600; letter-spacing: 0.08em; }
nav a { font-size: 0.88rem; }
.btn, button { font-size: 0.84rem; }
.topbar, .foot { font-size: 0.78rem; }
.eyebrow, .special, .tile .more { font-size: 0.8rem; }
.hebdate, .parsha span { font-size: 0.85rem; }
.pair .label, thead th { font-size: 0.74rem; }
.fig figcaption, .hint, .note, .tile .sub, .daytext { font-style: normal; }
.fig figcaption { font-size: 0.85rem; }

@media (min-width: 700px) {
  .figrow.three { grid-template-columns: repeat(3, 1fr); }
  .jubilee { grid-template-columns: 9rem minmax(0, 1fr) 9rem; grid-template-areas: 's1 mid s2'; }
  .story .fig.left { float: left; width: 42%; margin: 0.3rem 1.4rem 0.8rem 0; }
  .story .fig.right { float: right; width: 42%; margin: 0.3rem 0 0.8rem 1.4rem; }
  .story .fig.small.left, .story .fig.small.right { width: 30%; max-width: none; }
  .strip { grid-template-columns: repeat(4, 1fr); }
}
'''
s=open("/home/claude/site_v3.html").read()
calc=open("/home/claude/vintage_tabs_backup.html").read().split("/*CALC-START*/")[1].split("/*CALC-END*/")[0].strip()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a,s.count(a))
    s=s.replace(a,b)
rep("/*CALC*/",calc)
a=s.index("<!-- OUR SHUL -->"); b=s.index("<!-- DONATE -->")
s=s[:a]+ABOUT+s[b:]
rep("\n@media (min-width: 860px) {", CSS+"\n@media (min-width: 860px) {")
rep("  </div></section>\n</div>\n\n<!-- DAVENING -->","  </div></section>\n"+STRIP+"</div>\n\n<!-- DAVENING -->")
# hero: the old sign as a faint backdrop
rep("background: var(--ink); color: #eadfc4; display: grid;","background: linear-gradient(rgba(28, 22, 16, .86), rgba(28, 22, 16, .93)), url(img/old-sign.jpg) center / cover, var(--ink); color: #eadfc4; display: grid;")
for h3,tag in [("This Shabbos","שבת"),("Weekday Minyanim","חול"),("Daf Yomi","דף היומי"),("Support the Shul","צדקה")]:
    rep(f"<h3>{h3}</h3>",f'<span class="tag" lang="he" dir="rtl" aria-hidden="true">{tag}</span><h3>{h3}</h3>')
# contact page email was already removed in the live copy; do the same here
e='''      <h2>Email</h2>
      <p style="margin:0" class="email"><a href="mailto:Chevrashas1926@gmail.com">Chevrashas1926@gmail.com</a></p>
      <h2 style="margin-top:0.9rem">Davening</h2>'''
if e in s: s=s.replace(e,"      <h2>Davening</h2>")
assert "/*CALC*/" not in s
print(s.count("<div"),s.count("</div>"),s.count("<figure"),s.count("</figure>"))
open("/home/claude/site/index.html","w").write(s)
z=zipfile.ZipFile("/home/claude/chevra-shas-website.zip","w",zipfile.ZIP_DEFLATED)
z.write("/home/claude/site/index.html","index.html"); z.write("/home/claude/site/logo.png","logo.png")
for n in PICS: z.write(OUT+n+".jpg","img/"+n+".jpg")
for n in ("emblem-ink.png","emblem-light.png","stamp-english.png","stamp-hebrew.png"): z.write(OUT+n,"img/"+n)
z.close(); print(os.path.getsize("/home/claude/chevra-shas-website.zip")//1024,"KB")
