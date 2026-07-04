<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bêêjây — builds</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root{
    --ink:#0d1117;
    --ink-soft:#141b24;
    --paper:#eef1ee;
    --teal:#4adede;
    --coral:#ff6b6b;
    --slate:#7b8794;
    --line: rgba(238,241,238,0.12);
  }
  *{margin:0;padding:0;box-sizing:border-box;}
  html{scroll-behavior:smooth;}
  body{
    background:var(--ink);
    color:var(--paper);
    font-family:'Inter',sans-serif;
    line-height:1.5;
    overflow-x:hidden;
  }
  ::selection{background:var(--teal);color:var(--ink);}

  a{color:inherit;text-decoration:none;}

  .wrap{max-width:920px;margin:0 auto;padding:0 24px;}

  /* ---------- NAV ---------- */
  nav{
    position:sticky;top:0;z-index:50;
    background:rgba(13,17,23,0.85);
    backdrop-filter:blur(10px);
    border-bottom:1px solid var(--line);
  }
  nav .wrap{
    display:flex;justify-content:space-between;align-items:center;
    height:56px;
  }
  .brand{
    font-family:'JetBrains Mono',monospace;
    font-size:14px;color:var(--teal);
    letter-spacing:0.02em;
  }
  .brand span{color:var(--slate);}
  .navlinks{display:flex;gap:22px;font-family:'JetBrains Mono',monospace;font-size:13px;color:var(--slate);}
  .navlinks a:hover{color:var(--paper);}

  /* ---------- HERO / TERMINAL ---------- */
  .hero{
    padding:72px 0 56px;
    border-bottom:1px solid var(--line);
  }
  .terminal{
    background:var(--ink-soft);
    border:1px solid var(--line);
    border-radius:10px;
    overflow:hidden;
    box-shadow:0 30px 60px -30px rgba(0,0,0,0.6);
  }
  .term-bar{
    display:flex;align-items:center;gap:8px;
    padding:10px 14px;
    background:rgba(255,255,255,0.03);
    border-bottom:1px solid var(--line);
  }
  .dot{width:10px;height:10px;border-radius:50%;}
  .dot.r{background:#ff5f56;}
  .dot.y{background:#ffbd2e;}
  .dot.g{background:#27c93f;}
  .term-title{
    margin-left:8px;font-family:'JetBrains Mono',monospace;
    font-size:12px;color:var(--slate);
  }
  .term-body{
    padding:26px 22px 30px;
    font-family:'JetBrains Mono',monospace;
    font-size:14px;
    min-height:210px;
  }
  .term-line{color:var(--slate);margin-bottom:4px;}
  .term-line .prompt{color:var(--teal);}
  #typed{color:var(--paper);white-space:pre-wrap;}
  .cursor{
    display:inline-block;width:8px;height:16px;
    background:var(--teal);vertical-align:-3px;
    animation:blink 1s step-end infinite;
  }
  @keyframes blink{50%{opacity:0;}}

  .hero-tagline{
    margin-top:26px;
    font-family:'Space Grotesk',sans-serif;
    font-weight:600;
    font-size:clamp(28px,5vw,42px);
    line-height:1.15;
    max-width:680px;
  }
  .hero-tagline .accent{color:var(--teal);}
  .hero-sub{
    margin-top:14px;color:var(--slate);
    font-size:16px;max-width:520px;
  }

  /* ---------- SECTION LABELS ---------- */
  .section{padding:60px 0;border-bottom:1px solid var(--line);}
  .section:last-of-type{border-bottom:none;}
  .eyebrow{
    font-family:'JetBrains Mono',monospace;
    font-size:12px;color:var(--coral);
    letter-spacing:0.08em;text-transform:uppercase;
    margin-bottom:10px;display:flex;align-items:center;gap:10px;
  }
  .eyebrow::after{
    content:'';flex:1;height:1px;background:var(--line);
  }
  .section h2{
    font-family:'Space Grotesk',sans-serif;
    font-size:clamp(22px,3.5vw,30px);
    font-weight:600;margin-bottom:8px;
  }
  .section-intro{color:var(--slate);max-width:560px;margin-bottom:34px;font-size:15px;}

  /* ---------- PROJECT CARDS ---------- */
  .projects{display:flex;flex-direction:column;gap:18px;}
  .card{
    border:1px solid var(--line);
    border-radius:12px;
    padding:24px;
    background:linear-gradient(180deg, rgba(255,255,255,0.02), transparent);
    position:relative;
    transition:border-color .25s ease, transform .25s ease;
  }
  .card:hover{border-color:var(--card-accent, var(--teal));transform:translateY(-2px);}
  .card-top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:12px;}
  .card-name{
    font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:20px;
  }
  .card-tag{
    font-family:'JetBrains Mono',monospace;font-size:11px;
    padding:4px 9px;border-radius:20px;white-space:nowrap;
    border:1px solid currentColor;
  }
  .card-desc{color:var(--slate);font-size:14.5px;max-width:520px;margin-bottom:14px;}
  .stack{display:flex;gap:8px;flex-wrap:wrap;}
  .chip{
    font-family:'JetBrains Mono',monospace;font-size:11px;
    color:var(--slate);
    border:1px solid var(--line);
    padding:3px 8px;border-radius:6px;
  }

  .card[data-accent="teal"]{--card-accent:var(--teal);}
  .card[data-accent="coral"]{--card-accent:var(--coral);}
  .card[data-accent="violet"]{--card-accent:#b39ddb;}
  .card[data-accent="teal"] .card-tag{color:var(--teal);}
  .card[data-accent="coral"] .card-tag{color:var(--coral);}
  .card[data-accent="violet"] .card-tag{color:#b39ddb;}

  /* ---------- ABOUT / STRIP ---------- */
  .about-grid{
    display:grid;grid-template-columns:1fr 1fr;gap:24px;
  }
  @media(max-width:640px){.about-grid{grid-template-columns:1fr;}}
  .about-text p{color:var(--slate);font-size:15px;margin-bottom:14px;}
  .about-text strong{color:var(--paper);}
  .facts{
    font-family:'JetBrains Mono',monospace;font-size:13px;
    border-left:2px solid var(--line);padding-left:18px;
  }
  .fact{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px dashed var(--line);}
  .fact:last-child{border-bottom:none;}
  .fact-k{color:var(--slate);}
  .fact-v{color:var(--paper);text-align:right;}

  /* ---------- FOOTER ---------- */
  footer{padding:36px 0 50px;}
  footer .wrap{
    display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;
  }
  .footer-note{color:var(--slate);font-size:13px;font-family:'JetBrains Mono',monospace;}
  .footer-links{display:flex;gap:16px;font-family:'JetBrains Mono',monospace;font-size:13px;}
  .footer-links a{color:var(--slate);}
  .footer-links a:hover{color:var(--teal);}

  @media (prefers-reduced-motion: reduce){
    .cursor{animation:none;}
    html{scroll-behavior:auto;}
  }
</style>
</head>
<body>

<nav>
  <div class="wrap">
    <div class="brand">bêêjây<span>.dev</span></div>
    <div class="navlinks">
      <a href="#work">work</a>
      <a href="#about">about</a>
    </div>
  </div>
</nav>

<header class="hero">
  <div class="wrap">
    <div class="terminal">
      <div class="term-bar">
        <div class="dot r"></div><div class="dot y"></div><div class="dot g"></div>
        <div class="term-title">whoami — bêêjây</div>
      </div>
      <div class="term-body">
        <div class="term-line"><span class="prompt">$</span> whoami</div>
        <div id="typed"></div><span class="cursor" id="cur"></span>
      </div>
    </div>

    <h1 class="hero-tagline">Nursing student by <span class="accent">day</span>. Shipping chatbots by <span class="accent">night</span>.</h1>
    <p class="hero-sub">A small corner of the internet for the things I build when I'm not memorizing drug classifications.</p>
  </div>
</header>

<section class="section" id="work">
  <div class="wrap">
    <div class="eyebrow">selected builds</div>
    <h2>Things I've made</h2>
    <p class="section-intro">Mostly React, mostly late at night, always an excuse to try a new UI idea.</p>

    <div class="projects">

      <div class="card" data-accent="teal">
        <div class="card-top">
          <div class="card-name">Echo</div>
          <div class="card-tag">AI companion</div>
        </div>
        <p class="card-desc">A React-based AI chat companion powered by the Claude API. Recognizes me by name and holds a consistent personality across sessions.</p>
        <div class="stack">
          <span class="chip">React</span>
          <span class="chip">Claude API</span>
          <span class="chip">Custom personality</span>
        </div>
      </div>

      <div class="card" data-accent="violet">
        <div class="card-top">
          <div class="card-name">Nova</div>
          <div class="card-tag">first AI project</div>
        </div>
        <p class="card-desc">A glassmorphism-styled chatbot with its own custom personality. The project that got me hooked on building AI-powered interfaces.</p>
        <div class="stack">
          <span class="chip">React</span>
          <span class="chip">Glassmorphism UI</span>
        </div>
      </div>

      <div class="card" data-accent="coral">
        <div class="card-top">
          <div class="card-name">CodeFeed</div>
          <div class="card-tag">news reader</div>
        </div>
        <p class="card-desc">A VS Code-themed news reader — tabs, a sidebar, and a syntax-highlighter aesthetic applied to reading headlines instead of code.</p>
        <div class="stack">
          <span class="chip">HTML/CSS/JS</span>
          <span class="chip">Editor-inspired UI</span>
        </div>
      </div>

    </div>
  </div>
</section>

<section class="section" id="about">
  <div class="wrap">
    <div class="eyebrow">about</div>
    <h2>Two tracks, one person</h2>
    <div class="about-grid">
      <div class="about-text">
        <p><strong>Nursing is the day job in training</strong> — clinical foundations, pharmacology, perioperative care. Lots of study guides, lots of memorization, lots of coffee.</p>
        <p><strong>Building is the side quest</strong> — chatbots, small web apps, and interfaces I make just to see if I can. No CS degree required, just curiosity and a lot of trial and error.</p>
      </div>
      <div class="facts">
        <div class="fact"><span class="fact-k">studying</span><span class="fact-v">Nursing</span></div>
        <div class="fact"><span class="fact-k">building with</span><span class="fact-v">React + Claude API</span></div>
        <div class="fact"><span class="fact-k">currently reading</span><span class="fact-v">Invincible</span></div>
        <div class="fact"><span class="fact-k">status</span><span class="fact-v">probably debugging something</span></div>
      </div>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="footer-note">built with html, css, and a bit of stubbornness</div>
    <div class="footer-links">
      <a href="#work">work</a>
      <a href="#about">about</a>
    </div>
  </div>
</footer>

<script>
  const text = "nursing student. builds things for fun. probably has a study guide open in another tab right now.";
  const el = document.getElementById('typed');
  const cur = document.getElementById('cur');
  let i = 0;
  function type(){
    if(i <= text.length){
      el.textContent = text.slice(0,i);
      i++;
      setTimeout(type, 28);
    }
  }
  type();
</script>

</body>
</html>