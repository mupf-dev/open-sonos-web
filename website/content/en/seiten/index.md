---
title: Home
summary: OSW (Open Sonos Web) – a clean, open-source web interface for Sonos speakers with all rooms, groups, Spotify, synced lyrics and a stage view. Light and dark, local, no cloud.
hero: ja
de: index
---
::: html
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Open source · MIT · Local · No cloud</p>
      <h1 id="hero-title">Your music.<br><span class="hl">In the browser. Calm and clear.</span></h1>
      <p class="lead"><strong>OSW (Open Sonos Web)</strong> is a clean, open-source web interface for every room – with Spotify browsing, synced lyrics and a full-screen stage view. In white or in black.</p>
      <div class="buttons">
        <a class="btn primary" href="quick-start.html">Up and running in two minutes</a>
        <a class="btn" href="features.html">What OSW does</a>
      </div>
      <ol class="flow" aria-label="The short version">
        <li><b>Clone</b></li><li>./run.sh</li><li>open the browser</li><li><b>music</b></li>
      </ol>
    </div>
    <figure class="art-card real">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="../assets/img/now-dark.webp" width="1600" height="1000">
        <img src="../assets/img/now-light.webp" width="1600" height="1000" decoding="async" alt="OSW now-playing view: large album cover, title, progress bar, playback controls and per-room volume.">
      </picture>
      <figcaption>Now playing – taken in demo mode.</figcaption>
    </figure>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Key facts">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></span><div><b>0 cloud</b><span>talks directly to the speakers on your home network</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/><path d="M3 3l18 18"/></svg></span><div><b>0 accounts</b><span>no sign-in, no tracking</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z"/></svg></span><div><b>Light + dark</b><span>follows your system or switch with one click</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 5h9M8 3v2M6 5c0 4 3 7 6 8M11 5c-1 4-4 7-7 8"/><path d="M13 21l4-10 4 10M14.5 18h5"/></svg></span><div><b>EN + DE</b><span>more languages as one JSON file</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="features">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Features</p>
      <h2 id="features">Everything you use the Sonos app for, day to day.</h2>
      <p>OSW talks directly to your speakers on the home network – no account, no cloud, no tracking.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 4.6v14.8l12.3-7.4z"/></svg></span><h3>Playback</h3><p>Play/pause, seek, shuffle, repeat, crossfade, sleep timer, TV and line-in.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg></span><h3>Rooms &amp; groups</h3><p>Group and ungroup rooms, party mode, group and per-room volume.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><h3>Music services</h3><p>Browse Spotify and more – a home page with reorderable rows, your library, search.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 6h13M3 12h13M3 18h8M16 15v6l5-3z"/></svg></span><h3>Queue &amp; playlists</h3><p>Drag &amp; drop reordering, save the queue as a playlist, playlists with cover mosaics.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M5 3 2 6M19 3l3 3"/></svg></span><h3>Alarms</h3><p>Create and edit alarms – specific weekdays, favorites as wake-up music, volume, duration.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/></svg></span><h3>Sound &amp; device</h3><p>Bass, treble, balance, loudness, night mode, speech enhancement, sub, surround, LED, button lock.</p></li>
    </ul>
    <p class="note"><a href="features.html">All features in detail</a></p>
  </div>
</section>

<section class="section alt" aria-labelledby="stage">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Stage view</p>
      <h2 id="stage">Less menu.<br>More music.</h2>
      <p class="muted-lead">An alternative now-playing view for a tablet, a TV or a second screen.</p>
      <ul class="checks">
        <li>Large cover art, background tinted with the album's colors</li>
        <li>Time-synced lyrics (LRCLIB)</li>
        <li>Artist info with photo (Wikipedia)</li>
        <li>Muted, synced music video – blurred in the background or up front</li>
        <li>Controls fade away, full screen with one click</li>
      </ul>
    </div>
    <figure class="art-card real">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="../assets/img/stage-lyrics-dark.webp" width="1600" height="1000">
        <img src="../assets/img/stage-lyrics-light.webp" width="1600" height="1000" loading="lazy" decoding="async" alt="Stage view with large cover and time-synced lyrics, the current line highlighted.">
      </picture>
      <figcaption>Stage view with synced lyrics. <a href="interface.html">More views</a></figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="services">
  <div class="wrap split rev">
    <div>
      <p class="eyebrow">Music services</p>
      <h2 id="services">Your services,<br>row by row.</h2>
      <p class="muted-lead">Link once, then browse Spotify right in the interface. Every row scrolls sideways – and you decide the order, synced across all devices.</p>
    </div>
    <figure class="art-card real">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="../assets/img/library-dark.webp" width="1600" height="1000">
        <img src="../assets/img/library-light.webp" width="1600" height="1000" loading="lazy" decoding="async" alt="Music service home page with sideways-scrolling rows of playlists and albums.">
      </picture>
      <figcaption>Music service home page.</figcaption>
    </figure>
  </div>
</section>

<section class="section alt" aria-labelledby="start">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Quick start</p>
      <h2 id="start">Up and running in two minutes.</h2>
      <p>Runs wherever Python 3.10+ or Docker runs – ideally on a device on the same network as your speakers (Raspberry Pi, NAS, PC).</p>
    </div>
    <ol class="steps">
      <li><h3>Download</h3><p>Clone the repository: <code>git clone https://github.com/mupf-dev/open-sonos-web</code></p></li>
      <li><h3>Start</h3><p><code>./run.sh</code> sets up its own environment – or <code>docker compose up -d</code>.</p></li>
      <li><h3>Open</h3><p><code>http://localhost:8080</code> in your browser. If discovery finds nothing, enter the IP address of one speaker.</p></li>
      <li><h3>Just looking?</h3><p><code>./run.sh --demo</code> starts a simulated system with four rooms – exactly like on this page.</p></li>
    </ol>
    <p class="note"><a href="quick-start.html">Quick start with all commands</a> · <a href="docs/installation.html">Installation in detail</a></p>
  </div>
</section>

<section class="section cta" aria-labelledby="contribute-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Contribute</p>
      <h2 id="contribute-cta">Built in the open. Your language missing?</h2>
      <p>OSW is MIT-licensed and has no build step: Python (FastAPI + SoCo) and plain HTML, CSS and JavaScript. A new language is a single JSON file.</p>
      <div class="buttons">
        <a class="btn primary" href="https://github.com/mupf-dev/open-sonos-web" rel="noopener">Code on GitHub</a>
        <a class="btn" href="contribute.html">Contribute</a>
        <a class="btn" href="fine-print.html">Good to know</a>
      </div>
    </div>
    <div class="status">
      <p><span class="tag">Independent project</span></p>
      <p>OSW is not affiliated with, endorsed or sponsored by Sonos, Inc. Sonos is a trademark of Sonos, Inc.</p>
      <p>Setting up speakers, firmware updates, Trueplay tuning and voice assistants are still a job for the Sonos app.</p>
    </div>
  </div>
</section>
:::
