#!/usr/bin/env python3
"""GeneratorGrove static site builder.

Usage:  python3 build.py
Writes the full site into ./public/ (deploy that folder anywhere:
GitHub Pages, Cloudflare Pages, Netlify).

To add a tool: append a dict to TOOLS and re-run. To go live with ads:
set ADSENSE_CLIENT to your ca-pub-XXXX id and re-run.
"""
import json
import os
import shutil

# ---------------------------------------------------------------- config
SITE_NAME = "GeneratorGrove"
TAGLINE = "Free online generators — instant, private, no signup."
BASE_URL = "https://generatorgrove.com"  # update after buying the domain
ADSENSE_CLIENT = ""  # e.g. "ca-pub-1234567890123456" — leave blank until approved
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

# ---------------------------------------------------------------- tools
TOOLS = [
    {
        "slug": "random-phone-number-generator",
        "title": "Random Phone Number Generator",
        "short": "Generate random US phone numbers for testing, writing, and mock data.",
        "h1": "Random Phone Number Generator",
        "intro": "Generate random phone numbers instantly. Choose a format, pick how many you need, and copy them with one click. By default the tool uses the 555-01XX range that is reserved for fiction and testing, so the numbers never belong to a real person.",
        "controls": """
          <div class="row">
            <label>Format
              <select id="fmt">
                <option value="us555">US fictional (555-01XX) — safe for publishing</option>
                <option value="us">US style (XXX) XXX-XXXX</option>
                <option value="uk">UK style +44 7XXX XXXXXX</option>
                <option value="intl">International +1 XXXXXXXXXX</option>
              </select>
            </label>
            <label>How many
              <input type="number" id="qty" value="5" min="1" max="500">
            </label>
          </div>
          <button class="go" id="go">Generate numbers</button>
        """,
        "script": """
function rd(n){return Math.floor(Math.random()*n);}
function pad(n,l){return String(n).padStart(l,'0');}
function one(f){
  if(f==='us555'){return '('+(200+rd(700))+') 555-01'+pad(rd(100),2);}
  if(f==='us'){return '('+(200+rd(700))+') '+(200+rd(700))+'-'+pad(rd(10000),4);}
  if(f==='uk'){return '+44 7'+pad(rd(1000),3)+' '+pad(rd(1000000),6);}
  return '+1 '+(200+rd(700))+pad(rd(10000000),7);
}
document.getElementById('go').onclick=function(){
  var q=Math.min(500,Math.max(1,parseInt(document.getElementById('qty').value)||5));
  var f=document.getElementById('fmt').value,out=[];
  for(var i=0;i<q;i++)out.push(one(f));
  showResults(out);
};
""",
        "content": """
<h2>What is this tool for?</h2>
<p>Developers, QA testers, novelists, screenwriters, and teachers all need phone numbers that look real but aren't. Typing a made-up number by hand is slow, and accidentally using a real person's number in a published story or a demo database can cause genuine harm. This generator solves that in one click.</p>
<h2>Why the 555 range is the safe default</h2>
<p>In the North American Numbering Plan, the numbers 555-0100 through 555-0199 are officially reserved for fictional use — that's why movies and TV shows use them. Our default format draws only from that range, so anything you generate can be printed, filmed, or shipped in test data without ever ringing a stranger's phone. The other formats produce realistic-looking numbers for layout and validation testing, but they are randomly generated and not checked against real subscriber databases.</p>
<h2>Common uses</h2>
<ul>
<li><strong>Software testing:</strong> fill signup forms, CRM records, and databases with valid-format numbers.</li>
<li><strong>Fiction and screenwriting:</strong> give characters phone numbers that can safely appear on screen or in print.</li>
<li><strong>Design mockups:</strong> populate UI prototypes with realistic contact data.</li>
<li><strong>Privacy:</strong> use a placeholder where a real number isn't required.</li>
</ul>
""",
        "faq": [
            ("Are these real phone numbers?", "No. Numbers are generated randomly. The default 555-01XX format is officially reserved for fictional use in the US, so those numbers can never belong to a real subscriber."),
            ("Can I use these numbers to sign up for services?", "No — they won't receive calls or SMS. They are for testing, fiction, and mock data only."),
            ("Is there a limit?", "You can generate up to 500 numbers per click, and click as many times as you like. It's free."),
            ("Do you store the numbers I generate?", "No. Everything runs in your browser. Nothing is sent to or stored on our servers."),
        ],
    },
    {
        "slug": "dragonborn-name-generator",
        "title": "Dragonborn Name Generator (D&D)",
        "short": "Authentic Dragonborn first names and clan names for D&D 5e characters.",
        "h1": "Dragonborn Name Generator",
        "intro": "Roll up an authentic Dragonborn name for your next D&D character. Pick a gender, generate a batch, and each name comes paired with a traditional multi-syllable clan name — just like the Player's Handbook examples.",
        "controls": """
          <div class="row">
            <label>Gender
              <select id="gender">
                <option value="any">Any</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
            </label>
            <label>How many
              <input type="number" id="qty" value="6" min="1" max="50">
            </label>
          </div>
          <button class="go" id="go">Generate names</button>
        """,
        "script": """
var M=["Arjhan","Balasar","Bharash","Donaar","Ghesh","Heskan","Kriv","Medrash","Mehen","Nadarr","Pandjed","Patrin","Rhogar","Shamash","Shedinn","Tarhun","Torinn","Kaladra","Vorgash","Drakmor"];
var F=["Akra","Biri","Daar","Farideh","Harann","Havilar","Jheri","Kava","Korinn","Mishann","Nala","Perra","Raiann","Sora","Surina","Thava","Uadjit","Vezera","Zykara","Myrrith"];
var CS=["Clethtinthia","Daardendria","Delmirev","Drachedandion","Fenkenkabradon","Kepeshkmolik","Kerrhylon","Kimbatuul","Linxakasendalor","Myastan","Nemmonis","Norixius","Ophinshtalajiir","Prexijandilin","Shestendeliath","Turnuroth","Verthisathurgiesh","Yarjerit"];
var CE=["llor","rax","thas","don","muul","rrhy","xius","jiir","liath","roth","giesh","rit","ndalor","stan","nis"];
function rd(a){return a[Math.floor(Math.random()*a.length)];}
document.getElementById('go').onclick=function(){
  var g=document.getElementById('gender').value;
  var q=Math.min(50,Math.max(1,parseInt(document.getElementById('qty').value)||6));
  var out=[];
  for(var i=0;i<q;i++){
    var pool=g==='male'?M:g==='female'?F:(Math.random()<0.5?M:F);
    out.push(rd(pool)+' '+rd(CS)+rd(CE));
  }
  showResults(out);
};
""",
        "content": """
<h2>How Dragonborn names work</h2>
<p>In Dungeons &amp; Dragons lore, a Dragonborn's clan comes before self. A Dragonborn introduces themselves with a personal name granted at hatching, but it is the clan name — often long, ancient, and difficult for other races to pronounce — that carries their honor. Childhood nicknames are common among clutchmates, but formal occasions always call for the full clan name.</p>
<h2>What this generator produces</h2>
<p>This tool combines personal names drawn from the same phonetic patterns as the official Player's Handbook examples (hard consonants, breathy h's, and draconic r's) with procedurally assembled clan names in the traditional polysyllabic style — names like <em>Kepeshkmolikroth</em> or <em>Shestendeliathmuul</em>. Every click produces fresh combinations, so you can generate until one feels right for your character.</p>
<h2>Tips for choosing a Dragonborn name</h2>
<ul>
<li><strong>Say it out loud.</strong> Dragonborn names are meant to sound harsh and resonant at the table.</li>
<li><strong>Shorten for the table.</strong> Many players use the full name in introductions and a one-syllable nickname in play.</li>
<li><strong>Tie the clan to your backstory.</strong> Was your clan honored, exiled, or destroyed? The name is a hook your DM can use.</li>
</ul>
""",
        "faq": [
            ("Are these official D&D names?", "The personal names include examples in the style of the Player's Handbook lists plus original names built from the same sounds. Clan names are procedurally generated in the traditional style."),
            ("Can I use these names in my campaign or published adventure?", "Yes — generated names are yours to use freely in home games and original works."),
            ("Does it work for other dragon-folk races?", "The style suits any draconic character — half-dragons, kobold heroes, or dragon-blooded sorcerers."),
            ("Why are clan names so long?", "Lore-wise, Dragonborn clan names are ancient and carried with pride; length signals lineage. The generator reflects that convention."),
        ],
    },
    {
        "slug": "random-password-generator",
        "title": "Strong Random Password Generator",
        "short": "Create strong, random passwords locally in your browser. Nothing is transmitted.",
        "h1": "Strong Password Generator",
        "intro": "Generate strong random passwords instantly. Choose the length and character types, and copy the result with one click. Passwords are created locally in your browser using the cryptographically secure Web Crypto API — nothing is ever sent over the network.",
        "controls": """
          <div class="row">
            <label>Length
              <input type="number" id="len" value="16" min="6" max="128">
            </label>
            <label>How many
              <input type="number" id="qty" value="3" min="1" max="50">
            </label>
          </div>
          <div class="row checks">
            <label><input type="checkbox" id="lower" checked> a-z</label>
            <label><input type="checkbox" id="upper" checked> A-Z</label>
            <label><input type="checkbox" id="digits" checked> 0-9</label>
            <label><input type="checkbox" id="symbols" checked> !@#$%</label>
          </div>
          <button class="go" id="go">Generate passwords</button>
        """,
        "script": """
function secureInt(max){
  var u=new Uint32Array(1),lim=Math.floor(4294967296/max)*max;
  do{crypto.getRandomValues(u);}while(u[0]>=lim);
  return u[0]%max;
}
document.getElementById('go').onclick=function(){
  var sets=[];
  if(document.getElementById('lower').checked)sets.push('abcdefghijklmnopqrstuvwxyz');
  if(document.getElementById('upper').checked)sets.push('ABCDEFGHIJKLMNOPQRSTUVWXYZ');
  if(document.getElementById('digits').checked)sets.push('0123456789');
  if(document.getElementById('symbols').checked)sets.push('!@#$%^&*()-_=+[]{};:,.?');
  if(!sets.length){showResults(['Select at least one character type.']);return;}
  var all=sets.join('');
  var len=Math.min(128,Math.max(6,parseInt(document.getElementById('len').value)||16));
  var q=Math.min(50,Math.max(1,parseInt(document.getElementById('qty').value)||3));
  var out=[];
  for(var i=0;i<q;i++){
    var chars=sets.map(function(s){return s[secureInt(s.length)];});
    while(chars.length<len)chars.push(all[secureInt(all.length)]);
    for(var j=chars.length-1;j>0;j--){var k=secureInt(j+1),t=chars[j];chars[j]=chars[k];chars[k]=t;}
    out.push(chars.join(''));
  }
  showResults(out);
};
""",
        "content": """
<h2>What makes a password strong?</h2>
<p>Two things: length and randomness. A 16-character password drawn from all four character classes has more possible combinations than the number of seconds since the universe began — no attacker is brute-forcing that. What breaks passwords in practice is predictability (real words, dates, keyboard patterns) and reuse across sites. A random generator fixes the first problem; a password manager fixes the second.</p>
<h2>Why this generator is safe to use</h2>
<p>Every password is generated on your own device using <code>crypto.getRandomValues()</code>, the same cryptographically secure random source your browser uses for TLS. The page makes no network requests with your password, keeps no history, and stores nothing. When you close the tab, the passwords exist only where you pasted them.</p>
<h2>Recommendations</h2>
<ul>
<li><strong>Use 16+ characters</strong> for anything that matters; 20+ for email and banking.</li>
<li><strong>Never reuse</strong> a password across two sites — one breach then unlocks both.</li>
<li><strong>Use a password manager</strong> so you only ever memorize one strong master password.</li>
<li><strong>Turn on two-factor authentication</strong> wherever it's offered.</li>
</ul>
""",
        "faq": [
            ("Is it safe to generate passwords on a website?", "This tool runs entirely in your browser using the Web Crypto API. No password ever leaves your device — you can verify this by loading the page and disconnecting from the internet before generating."),
            ("How long should my password be?", "16 characters with mixed types is a strong baseline. Use 20+ for high-value accounts like email, which can reset everything else."),
            ("Are these passwords truly random?", "They use crypto.getRandomValues(), a cryptographically secure random number generator — not the weaker Math.random()."),
            ("Do you store generated passwords?", "No. There is no server component, no analytics on keystrokes, and no storage. Refreshing the page erases everything."),
        ],
    },
    {
        "slug": "random-number-generator",
        "title": "Random Number Generator",
        "short": "Pick random numbers in any range — with duplicates or without, sorted or shuffled.",
        "h1": "Random Number Generator",
        "intro": "Pick random numbers from any range. Set a minimum and maximum, choose how many you need, and decide whether repeats are allowed — perfect for raffles, giveaways, sampling, classroom picks, and games.",
        "controls": """
          <div class="row">
            <label>Min <input type="number" id="min" value="1"></label>
            <label>Max <input type="number" id="max" value="100"></label>
            <label>How many <input type="number" id="qty" value="1" min="1" max="1000"></label>
          </div>
          <div class="row checks">
            <label><input type="checkbox" id="unique"> No repeats</label>
            <label><input type="checkbox" id="sort"> Sort results</label>
          </div>
          <button class="go" id="go">Generate</button>
        """,
        "script": """
document.getElementById('go').onclick=function(){
  var mn=parseInt(document.getElementById('min').value)||0;
  var mx=parseInt(document.getElementById('max').value)||0;
  if(mn>mx){var t=mn;mn=mx;mx=t;}
  var q=Math.min(1000,Math.max(1,parseInt(document.getElementById('qty').value)||1));
  var uniq=document.getElementById('unique').checked;
  var range=mx-mn+1;
  if(uniq&&q>range){showResults(['Range only has '+range+' unique numbers — lower the count or widen the range.']);return;}
  var out=[];
  if(uniq){
    var pool=[];for(var i=mn;i<=mx;i++)pool.push(i);
    for(var j=0;j<q;j++)out.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0]);
  }else{
    for(var k=0;k<q;k++)out.push(mn+Math.floor(Math.random()*range));
  }
  if(document.getElementById('sort').checked)out.sort(function(a,b){return a-b;});
  showResults(out.map(String));
};
""",
        "content": """
<h2>A fair way to pick numbers</h2>
<p>Whether you're drawing a raffle winner, assigning teams, sampling survey respondents, or settling who goes first, humans are famously bad at picking "random" numbers — we avoid repeats, favor 7, and cluster in the middle of ranges. A generator removes the bias and gives everyone the same odds.</p>
<h2>Features</h2>
<ul>
<li><strong>Any range:</strong> negative numbers, big numbers, whatever you need.</li>
<li><strong>No-repeats mode:</strong> ideal for raffles and prize draws where each number can win once.</li>
<li><strong>Bulk generation:</strong> up to 1,000 numbers at a time, sorted or in draw order.</li>
<li><strong>One-click copy:</strong> paste results straight into a spreadsheet or chat.</li>
</ul>
<h2>Common uses</h2>
<p>Giveaway winner selection (number your entrants, generate one number with no repeats), classroom student pickers, lottery-style games, dice replacement for board games (set 1–6), random sampling for research, and quick decision making when you just need the universe to choose.</p>
""",
        "faq": [
            ("Is this generator fair?", "Yes — every number in your range has an equal chance on every draw. In no-repeats mode, remaining numbers stay equally likely."),
            ("Can I generate negative numbers?", "Yes. Set the minimum to any negative value, e.g. -50 to 50."),
            ("How do I run a giveaway with it?", "Number your entrants 1 to N, set min=1 and max=N, enable no-repeats, and generate as many winners as you have prizes."),
            ("Can other people see my results?", "No. Generation happens in your browser and results are never uploaded."),
        ],
    },
    {
        "slug": "fantasy-tavern-name-generator",
        "title": "Fantasy Tavern Name Generator",
        "short": "Instant tavern and inn names for D&D campaigns, fantasy novels, and games.",
        "h1": "Tavern Name Generator",
        "intro": "Need a tavern for tonight's session? Generate classic fantasy inn names — from cozy village alehouses to dockside dives — complete with the timeless 'The [Adjective] [Noun]' style that makes players feel at home immediately.",
        "controls": """
          <div class="row">
            <label>How many
              <input type="number" id="qty" value="8" min="1" max="50">
            </label>
          </div>
          <button class="go" id="go">Generate tavern names</button>
        """,
        "script": """
var ADJ=["Prancing","Drunken","Golden","Rusty","Laughing","Sleeping","Wandering","Salty","Gilded","Broken","Crooked","Merry","Silver","Howling","Thirsty","Blushing","Grumpy","Velvet","Smoking","Dancing","Weary","Copper","Crimson","Whistling","Bearded"];
var NOUN=["Pony","Dragon","Goblet","Anchor","Griffin","Barrel","Minstrel","Boar","Stag","Lantern","Kraken","Maiden","Hammer","Rooster","Wyvern","Flagon","Badger","Crow","Unicorn","Cauldron","Axe","Mermaid","Toad","Gargoyle","Hearth"];
var SUFFIX=["","",""," Inn"," Tavern"," Alehouse"," & Flagon"," Rest"];
function rd(a){return a[Math.floor(Math.random()*a.length)];}
document.getElementById('go').onclick=function(){
  var q=Math.min(50,Math.max(1,parseInt(document.getElementById('qty').value)||8));
  var out=[],seen={};
  while(out.length<q){
    var n='The '+rd(ADJ)+' '+rd(NOUN)+rd(SUFFIX);
    if(!seen[n]){seen[n]=1;out.push(n);}
  }
  showResults(out);
};
""",
        "content": """
<h2>Every adventure starts in a tavern</h2>
<p>It's the oldest opening in tabletop gaming for a reason: the tavern is where strangers meet, rumors circulate, and quests begin. But when players ask "what's this place called?", a flat "uh… the tavern" breaks the spell. A good name — The Prancing Pony, The Drunken Kraken — instantly gives the room character, and gives you improvisation hooks: who drinks at a place called The Broken Anchor?</p>
<h2>How to use the names</h2>
<ul>
<li><strong>Prep a district:</strong> generate ten names and drop them on your city map — each one is a location players might wander into.</li>
<li><strong>Improvise on the spot:</strong> keep this page open behind your DM screen for instant answers.</li>
<li><strong>Worldbuild from the name:</strong> The Gilded Stag suggests wealthy patrons; The Rusty Flagon suggests watered ale and dice games in the corner.</li>
<li><strong>Novels and games:</strong> the names are generated fresh and free to use in your own writing and projects.</li>
</ul>
""",
        "faq": [
            ("Can I use these names in published work?", "Yes — generated combinations are yours to use in campaigns, novels, and games."),
            ("Why do fantasy taverns all start with 'The'?", "It's a genre convention rooted in real medieval English inn names like The George or The White Hart — signboards for a mostly illiterate public used simple pictures, hence 'The [Picture]'."),
            ("Will I get duplicates?", "Not within one batch — the generator skips repeats until your requested count is filled."),
            ("Can you add name styles?", "The generator is updated over time; the classic style covers the vast majority of table needs."),
        ],
    },
    {
        "slug": "elf-name-generator",
        "title": "Elf Name Generator",
        "short": "Melodic elven names for D&D, fantasy fiction, and online characters.",
        "h1": "Elf Name Generator",
        "intro": "Generate flowing, melodic elven names in the classic high-fantasy style. Choose a gender, generate a batch, and each name comes with an evocative elven family name like Moonwhisper or Dawnstrider.",
        "controls": """
          <div class="row">
            <label>Gender
              <select id="gender">
                <option value="any">Any</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
            </label>
            <label>How many
              <input type="number" id="qty" value="6" min="1" max="50">
            </label>
          </div>
          <button class="go" id="go">Generate names</button>
        """,
        "script": """
var MS=["Ael","Aer","Ara","Cael","Elo","Fae","Gal","Ith","Lau","Leo","Myr","Rho","Syl","Thal","Var","Eol","Ill","Kor","Fen","Adr"];
var ME=["rian","dir","thas","ndir","dril","mir","las","nor","dan","ric","wyn","ael","ion","dor","fin"];
var FS=["Aela","Ary","Cael","Elae","Fael","Gwen","Ila","Lia","Mya","Nae","Sae","Syl","Thia","Vala","Yes","Ael","Ele","Ina","Lor","Sha"];
var FE=["ndra","riel","lia","nna","stra","thia","wen","nara","viel","lyn","sia","rae","mira","elle","nia"];
var FAM1=["Moon","Star","Dawn","Silver","Wind","Leaf","Night","Sun","Mist","Frost","Amber","Ever","Shadow","Bright","Gold","River","Storm","Dream"];
var FAM2=["whisper","song","strider","leaf","brook","shade","weaver","petal","gaze","light","wood","wind","runner","blossom","bow","crest","fall","spell"];
function rd(a){return a[Math.floor(Math.random()*a.length)];}
document.getElementById('go').onclick=function(){
  var g=document.getElementById('gender').value;
  var q=Math.min(50,Math.max(1,parseInt(document.getElementById('qty').value)||6));
  var out=[];
  for(var i=0;i<q;i++){
    var male=g==='male'||(g==='any'&&Math.random()<0.5);
    var first=male?rd(MS)+rd(ME):rd(FS)+rd(FE);
    out.push(first+' '+rd(FAM1)+rd(FAM2));
  }
  showResults(out);
};
""",
        "content": """
<h2>The sound of elven names</h2>
<p>Elven names across fantasy fiction share a musical fingerprint: liquid consonants (l, r, n), long vowels, and soft endings — Legolas, Elrond, Galadriel. This generator builds first names from those same phonetic ingredients, then pairs them with the nature-inspired family names common in tabletop lore: Moonwhisper, Silverbrook, Dawnstrider. The result reads as authentically elven at any gaming table.</p>
<h2>Choosing the right name</h2>
<ul>
<li><strong>Match the subrace:</strong> flowing three-syllable names suit high elves; shorter, sharper picks fit wood elves and rangers.</li>
<li><strong>Let the family name carry meaning:</strong> a Nightshade hints at a darker lineage than a Sunpetal — pick one that supports your backstory.</li>
<li><strong>Generate in batches:</strong> the fastest way to find "the one" is to roll six at a time and trust your gut reaction.</li>
</ul>
<h2>Beyond D&D</h2>
<p>Writers use elven names for fantasy novels and short stories; gamers use them for MMO characters, and worldbuilders for entire elven family trees. Everything generated here is free to use in your own projects, personal or published.</p>
""",
        "faq": [
            ("Are these names from Tolkien or D&D books?", "No — they are original combinations built from the phonetic patterns the genre shares, so they sound right without copying any published character."),
            ("Can I use a generated name in my novel or game?", "Yes, generated names are free to use in personal and commercial projects."),
            ("Do the names have meanings?", "The family names are transparent English compounds (Moonwhisper, Frostbow) you can assign meaning to in your own lore."),
            ("What if I want a darker, drow-style name?", "Generate a batch and favor the harder-sounding results, or pair a first name with Shadow- or Night- family names."),
        ],
    },
]

# ---------------------------------------------------------------- templates
CSS = """
:root{--bg:#0f1117;--card:#181b25;--ink:#e8eaf2;--mut:#9aa1b5;--acc:#6c8cff;--acc2:#22c55e;--line:#262b3b;--rad:14px}
*{box-sizing:border-box;margin:0;padding:0}
body{font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:880px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line);background:rgba(15,17,23,.9);position:sticky;top:0;backdrop-filter:blur(8px);z-index:5}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:60px}
.logo{font-weight:800;font-size:1.15rem;color:var(--ink)}
.logo span{color:var(--acc)}
nav a{color:var(--mut);margin-left:18px;font-size:.95rem}
main{padding:36px 0 60px}
h1{font-size:2rem;line-height:1.2;margin-bottom:10px}
.lede{color:var(--mut);font-size:1.06rem;margin-bottom:26px}
.tool{background:var(--card);border:1px solid var(--line);border-radius:var(--rad);padding:24px;margin-bottom:34px}
.row{display:flex;flex-wrap:wrap;gap:16px;margin-bottom:16px}
.row label{display:flex;flex-direction:column;gap:6px;font-size:.9rem;color:var(--mut)}
.row.checks label{flex-direction:row;align-items:center;gap:8px;color:var(--ink)}
input,select{background:#10131c;border:1px solid var(--line);color:var(--ink);border-radius:8px;padding:10px 12px;font-size:1rem;min-width:120px}
input[type=checkbox]{min-width:0;width:18px;height:18px;accent-color:var(--acc)}
button.go{background:var(--acc);color:#fff;border:0;border-radius:10px;padding:13px 26px;font-size:1.05rem;font-weight:700;cursor:pointer;width:100%}
button.go:hover{filter:brightness(1.1)}
.results{margin-top:20px;display:none}
.results.show{display:block}
.results ul{list-style:none;display:grid;gap:8px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.results li{background:#10131c;border:1px solid var(--line);border-radius:8px;padding:10px 14px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.98rem;cursor:pointer;overflow-wrap:anywhere}
.results li:hover{border-color:var(--acc)}
.copyall{margin-top:14px;background:transparent;color:var(--acc);border:1px solid var(--acc);border-radius:8px;padding:9px 18px;cursor:pointer;font-size:.95rem}
.hint{color:var(--mut);font-size:.85rem;margin-top:10px}
article h2{font-size:1.35rem;margin:30px 0 10px}
article p,article ul{color:#c6cbda;margin-bottom:14px}
article ul{padding-left:22px}
article li{margin-bottom:6px}
.faq details{border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin-bottom:10px;background:var(--card)}
.faq summary{cursor:pointer;font-weight:600}
.faq p{margin:10px 0 0;color:#c6cbda}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));margin-top:26px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--rad);padding:20px;display:block;color:var(--ink)}
.card:hover{border-color:var(--acc);text-decoration:none}
.card h3{font-size:1.08rem;margin-bottom:6px;color:var(--acc)}
.card p{color:var(--mut);font-size:.92rem}
.ad-slot{min-height:90px;display:flex;align-items:center;justify-content:center;border:1px dashed var(--line);border-radius:10px;color:#3d4358;font-size:.8rem;margin:28px 0}
footer{border-top:1px solid var(--line);padding:26px 0;color:var(--mut);font-size:.88rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between}
footer a{color:var(--mut);margin-right:14px}
@media(max-width:600px){h1{font-size:1.5rem}nav a{margin-left:10px;font-size:.85rem}}
"""

SHARED_JS = """
function showResults(items){
  var box=document.getElementById('results');
  var ul=box.querySelector('ul');
  ul.innerHTML='';
  items.forEach(function(t){
    var li=document.createElement('li');
    li.textContent=t;
    li.title='Click to copy';
    li.onclick=function(){navigator.clipboard.writeText(t);li.style.borderColor='#22c55e';setTimeout(function(){li.style.borderColor='';},600);};
    ul.appendChild(li);
  });
  box.classList.add('show');
  window._last=items;
}
function copyAll(){
  if(window._last){navigator.clipboard.writeText(window._last.join('\\n'));
    var b=document.getElementById('copyall');b.textContent='Copied!';setTimeout(function(){b.textContent='Copy all';},900);}
}
"""


def adsense_head():
    if not ADSENSE_CLIENT:
        return ""
    return ('<script async src="https://pagead2.googlesyndication.com/pagead/js/'
            f'adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>')


def ad_slot():
    if ADSENSE_CLIENT:
        return ('<div class="ad-slot"><ins class="adsbygoogle" style="display:block" '
                f'data-ad-client="{ADSENSE_CLIENT}" data-ad-format="auto" '
                'data-full-width-responsive="true"></ins>'
                '<script>(adsbygoogle=window.adsbygoogle||[]).push({});</script></div>')
    return '<div class="ad-slot">ad slot</div>'


def page(title, desc, path, body, extra_head="", rel="./"):
    # rel = path prefix back to site root; keeps the site working under any
    # base URL (github.io project subpath, custom domain, local preview)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE_URL}{path}">
<link rel="stylesheet" href="{rel}assets/style.css">
{adsense_head()}{extra_head}
</head>
<body>
<header><div class="wrap">
<a class="logo" href="{rel}index.html">Generator<span>Grove</span></a>
<nav><a href="{rel}index.html">All tools</a><a href="{rel}about.html">About</a><a href="{rel}contact.html">Contact</a></nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<div>© 2026 {SITE_NAME}. All tools run in your browser — we never see your data.</div>
<div><a href="{rel}about.html">About</a><a href="{rel}privacy.html">Privacy</a><a href="{rel}terms.html">Terms</a><a href="{rel}contact.html">Contact</a></div>
</div></footer>
</body>
</html>"""


def tool_page(t):
    faq_html = '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"]
    ) + "</section>"
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in t["faq"]],
    })
    body = f"""
<h1>{t['h1']}</h1>
<p class="lede">{t['intro']}</p>
<div class="tool">
{t['controls']}
<div class="results" id="results">
<ul></ul>
<button class="copyall" id="copyall" onclick="copyAll()">Copy all</button>
<p class="hint">Click any result to copy it.</p>
</div>
</div>
{ad_slot()}
<article>
{t['content']}
</article>
{faq_html}
{ad_slot()}
<script>{SHARED_JS}{t['script']}</script>
"""
    extra = f'<script type="application/ld+json">{faq_ld}</script>'
    return page(f"{t['title']} — Free Online Tool | {SITE_NAME}",
                t["short"], f"/tools/{t['slug']}/", body, extra, rel="../../")


def home_page():
    cards = "".join(
        f'<a class="card" href="tools/{t["slug"]}/"><h3>{t["h1"]}</h3><p>{t["short"]}</p></a>'
        for t in TOOLS)
    body = f"""
<h1>Free online generators</h1>
<p class="lede">{TAGLINE} Every tool runs entirely in your browser — fast, private, and free forever.</p>
<div class="grid">{cards}</div>
{ad_slot()}
<article>
<h2>Why {SITE_NAME}?</h2>
<p>Simple tools shouldn't require accounts, downloads, or ad-choked pages that take ten seconds to load. Every generator on this site is a single lightweight page that works instantly on phone and desktop, and processes everything locally in your browser — we literally cannot see what you generate.</p>
<h2>New tools regularly</h2>
<p>We add generators based on what people actually search for. Missing something? <a href="contact.html">Tell us</a> and it may become the next tool on the grove.</p>
</article>
"""
    return page(f"{SITE_NAME} — Free Online Generators",
                "Free online generators: phone numbers, passwords, D&D names, random numbers and more. Instant, private, no signup.",
                "/", body)


LEGAL = {
    "about.html": ("About", f"""
<h1>About {SITE_NAME}</h1>
<article>
<p>{SITE_NAME} is a collection of free, fast, browser-based generator tools. The site was built on a simple belief: small utilities should be instant, work on any device, and respect your privacy.</p>
<h2>How the tools work</h2>
<p>Every generator runs entirely in your browser using JavaScript. When you generate a password, a name, or a number, that computation happens on your device — nothing you generate is transmitted to, or stored on, our servers.</p>
<h2>How the site is funded</h2>
<p>The site is supported by unobtrusive display advertising, which keeps every tool free with no accounts and no paywalls.</p>
<h2>Contact</h2>
<p>Questions, bug reports, or tool requests: see the <a href="contact.html">contact page</a>.</p>
</article>"""),
    "privacy.html": ("Privacy Policy", f"""
<h1>Privacy Policy</h1>
<article>
<p><em>Last updated: July 2026</em></p>
<h2>What we collect</h2>
<p>The generator tools on this site run entirely in your browser. Values you enter and results you generate are never sent to our servers.</p>
<h2>Advertising</h2>
<p>We use Google AdSense to display advertising. Google and its partners may use cookies to serve ads based on your prior visits to this or other websites. You can opt out of personalized advertising by visiting <a href="https://adssettings.google.com" rel="noopener">Google Ads Settings</a>. Third-party vendors' use of advertising cookies enables them and their partners to serve ads based on your visits to this and other sites.</p>
<h2>Analytics</h2>
<p>We may use privacy-respecting, aggregate analytics to understand which tools are used most. This data does not identify you personally.</p>
<h2>Cookies</h2>
<p>Beyond advertising cookies described above, this site sets no tracking cookies of its own.</p>
<h2>Your rights</h2>
<p>Depending on your jurisdiction (including GDPR and CCPA), you may have rights to access or delete personal data. Since our tools do not collect personal data, such requests generally apply to our advertising partners — see Google's privacy documentation linked above.</p>
<h2>Contact</h2>
<p>Privacy questions: see the <a href="contact.html">contact page</a>.</p>
</article>"""),
    "terms.html": ("Terms of Use", f"""
<h1>Terms of Use</h1>
<article>
<p><em>Last updated: July 2026</em></p>
<h2>Use of the tools</h2>
<p>All tools on {SITE_NAME} are provided free of charge for personal and commercial use. Generated output (names, numbers, passwords) is yours to use without attribution.</p>
<h2>No warranty</h2>
<p>Tools are provided "as is" without warranty of any kind. While we aim for accuracy and reliability, we do not guarantee that any tool is error-free or fit for a particular purpose. Do not use generated phone numbers to contact real parties; do not rely on any tool as your sole security control.</p>
<h2>Acceptable use</h2>
<p>You may not use this site's output to impersonate others, harass, defraud, or violate any law.</p>
<h2>Limitation of liability</h2>
<p>To the maximum extent permitted by law, {SITE_NAME} shall not be liable for any damages arising from the use of this site or its tools.</p>
<h2>Changes</h2>
<p>We may update these terms; continued use of the site constitutes acceptance of the current version.</p>
</article>"""),
    "contact.html": ("Contact", f"""
<h1>Contact</h1>
<article>
<p>Found a bug, want a new generator, or have a business inquiry?</p>
<p>Email: <strong>hello@generatorgrove.com</strong> (update once domain email is configured)</p>
<p>We read everything and prioritize tool requests that many users ask for.</p>
</article>"""),
}


def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    with open(os.path.join(OUT, "assets", "style.css"), "w") as f:
        f.write(CSS)
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(home_page())
    for name, (title, body) in LEGAL.items():
        with open(os.path.join(OUT, name), "w") as f:
            f.write(page(f"{title} | {SITE_NAME}", f"{title} for {SITE_NAME}.",
                         f"/{name}", body))
    for t in TOOLS:
        d = os.path.join(OUT, "tools", t["slug"])
        os.makedirs(d)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(tool_page(t))
    # 404
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(page(f"Page not found | {SITE_NAME}", "Page not found.", "/404.html",
                     '<h1>Page not found</h1><article><p>That page does not exist. '
                     '<a href="/">Browse all tools</a>.</p></article>'))
    # sitemap + robots
    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/tools/{t['slug']}/" for t in TOOLS] + \
           [f"{BASE_URL}/{n}" for n in LEGAL]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(sm)
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")
    print(f"built {len(TOOLS)} tools + {len(LEGAL)} pages -> {OUT}")


if __name__ == "__main__":
    build()
