#!/usr/bin/env python3
"""
Prestige Limousine — Website Setup Script
Run: python3 setup.py
"""

import os, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))

# ─── helpers ──────────────────────────────────────────────────────────────────

def wf(rel, content):
    full = os.path.join(BASE, rel)
    os.makedirs(os.path.dirname(full) if os.path.dirname(rel) else BASE, exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content.strip() + '\n')
    print(f'  ✓  {rel}')

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=BASE)
    return r.returncode == 0

# ─── shared <head> ────────────────────────────────────────────────────────────

_HEAD = '''  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PAGE_TITLE | Prestige Limousine Atlanta</title>
  <meta name="description" content="Atlanta premier luxury chauffeured transportation. Airport transfers, corporate travel, weddings, and events.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400;1,700&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            gold:   "#c9a84c",
            silver: "#a8a8a8",
            dark:   "#0d0d0d",
            d2:     "#141414",
            d3:     "#1c1c1c",
            d4:     "#252525"
          },
          fontFamily: {
            playfair: ['"Playfair Display"', "serif"],
            inter:    ["Inter", "sans-serif"]
          }
        }
      }
    }
  </script>
  <link rel="stylesheet" href="css/style.css">'''

def head(title):
    return _HEAD.replace('PAGE_TITLE', title)

# ─── shared nav ───────────────────────────────────────────────────────────────

_NAV = '''<nav id="navbar" class="fixed top-0 left-0 right-0 z-50 transition-all duration-300">
  <div class="max-w-7xl mx-auto px-6 lg:px-8 py-5 flex items-center justify-between">

    <a href="index.html" class="group flex flex-col leading-none">
      <span class="font-playfair font-bold tracking-[0.25em] text-gold text-xl">PRESTIGE</span>
      <span class="text-silver text-[0.55rem] tracking-[0.55em] uppercase">Limousine</span>
    </a>

    <ul class="hidden lg:flex items-center gap-8 text-sm font-inter font-medium">
      <li><a href="index.html"    class="nav-link ||home||">Home</a></li>
      <li><a href="services.html" class="nav-link ||services||">Services</a></li>
      <li><a href="fleet.html"    class="nav-link ||fleet||">Fleet</a></li>
      <li><a href="booking.html"  class="nav-link ||booking||">Contact</a></li>
      <li><a href="booking.html"  class="btn-gold py-2.5 px-7 text-sm ml-4">Book Now</a></li>
    </ul>

    <button id="menu-btn" class="lg:hidden p-2 space-y-1.5" aria-label="Toggle menu">
      <span class="hamburger"></span>
      <span class="hamburger"></span>
      <span class="hamburger"></span>
    </button>
  </div>

  <div id="mobile-menu" class="hidden lg:hidden border-t border-gold/20 bg-d2">
    <div class="px-6 py-5 space-y-4 font-inter text-sm">
      <a href="index.html"    class="block nav-link ||home||">Home</a>
      <a href="services.html" class="block nav-link ||services||">Services</a>
      <a href="fleet.html"    class="block nav-link ||fleet||">Fleet</a>
      <a href="booking.html"  class="block nav-link ||booking||">Contact</a>
      <a href="booking.html"  class="btn-gold block text-center py-3 mt-4">Book Now</a>
    </div>
  </div>
</nav>'''

def nav(active='home'):
    result = _NAV
    for p in ['home', 'services', 'fleet', 'booking']:
        result = result.replace(f'||{p}||', 'active' if p == active else '')
    return result

# ─── shared footer ────────────────────────────────────────────────────────────

FOOTER = '''<footer class="bg-d2 border-t border-gold/20 pt-16 pb-8">
  <div class="max-w-7xl mx-auto px-6 lg:px-8">
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">

      <div class="lg:col-span-1">
        <div class="flex flex-col mb-4">
          <span class="font-playfair font-bold tracking-[0.25em] text-gold text-xl">PRESTIGE</span>
          <span class="text-silver text-[0.55rem] tracking-[0.55em] uppercase">Limousine</span>
        </div>
        <p class="text-gray-400 text-sm leading-relaxed mb-5">
          Atlanta&rsquo;s premier luxury transportation service since 2009. Professional, punctual, and unmatched in elegance.
        </p>
        <div class="flex gap-3">
          <a href="#" class="social-btn" aria-label="Facebook">f</a>
          <a href="#" class="social-btn" aria-label="Instagram">in</a>
          <a href="#" class="social-btn" aria-label="Twitter">x</a>
        </div>
      </div>

      <div>
        <h4 class="footer-heading">Services</h4>
        <ul class="space-y-2 text-sm text-gray-400">
          <li><a href="services.html#airport"   class="footer-link">Airport Transfers</a></li>
          <li><a href="services.html#corporate" class="footer-link">Corporate Travel</a></li>
          <li><a href="services.html#weddings"  class="footer-link">Weddings</a></li>
          <li><a href="services.html#events"    class="footer-link">Events &amp; Concerts</a></li>
          <li><a href="services.html"           class="footer-link">Hourly Charters</a></li>
        </ul>
      </div>

      <div>
        <h4 class="footer-heading">Our Fleet</h4>
        <ul class="space-y-2 text-sm text-gray-400">
          <li><a href="fleet.html#sedans"    class="footer-link">Luxury Sedans</a></li>
          <li><a href="fleet.html#suvs"      class="footer-link">Executive SUVs</a></li>
          <li><a href="fleet.html#sprinters" class="footer-link">Sprinter Vans</a></li>
          <li><a href="fleet.html#stretch"   class="footer-link">Stretch Limousines</a></li>
          <li><a href="fleet.html"           class="footer-link">Mini Coaches</a></li>
        </ul>
      </div>

      <div>
        <h4 class="footer-heading">Contact</h4>
        <ul class="space-y-3 text-sm text-gray-400">
          <li class="flex items-start gap-2">
            <span class="text-gold mt-0.5">&#9742;</span>
            <a href="tel:+14045550100" class="footer-link">+1 (404) 555-0100</a>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-gold mt-0.5">&#9993;</span>
            <a href="mailto:reservations@prestigelimo.com" class="footer-link">reservations@prestigelimo.com</a>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-gold mt-0.5">&#9679;</span>
            <span>Atlanta, GA &amp; Surrounding Areas</span>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-gold mt-0.5">&#9201;</span>
            <span>Available 24/7, 365 days a year</span>
          </li>
        </ul>
      </div>
    </div>

    <div class="border-t border-gold/10 pt-6 flex flex-col md:flex-row justify-between items-center gap-4 text-xs text-gray-600">
      <p>&copy; 2025 Prestige Limousine. All rights reserved.</p>
      <div class="flex gap-6">
        <a href="#" class="hover:text-gold transition-colors">Privacy Policy</a>
        <a href="#" class="hover:text-gold transition-colors">Terms of Service</a>
        <a href="#" class="hover:text-gold transition-colors">Sitemap</a>
      </div>
    </div>
  </div>
</footer>'''

# ─── index.html ───────────────────────────────────────────────────────────────

def get_index():
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head("Home")}
</head>
<body class="bg-dark font-inter antialiased">

{nav("home")}

<!-- HERO -->
<section id="hero" class="relative min-h-screen flex items-center justify-center overflow-hidden">
  <div class="absolute inset-0 hero-bg">
    <div class="absolute inset-0 hero-grid"></div>
    <div class="absolute top-0 left-1/4 w-px h-full bg-gradient-to-b from-transparent via-gold/15 to-transparent"></div>
    <div class="absolute top-0 right-1/4 w-px h-full bg-gradient-to-b from-transparent via-gold/10 to-transparent"></div>
  </div>

  <div class="relative z-10 text-center px-4 max-w-5xl mx-auto pt-20">
    <div class="inline-flex items-center gap-4 mb-8 anim-fade">
      <div class="h-px w-12 bg-gradient-to-r from-transparent to-gold"></div>
      <span class="text-gold text-xs tracking-[0.45em] uppercase font-light">Premium Chauffeured Transportation</span>
      <div class="h-px w-12 bg-gradient-to-l from-transparent to-gold"></div>
    </div>

    <h1 class="text-6xl md:text-8xl font-playfair font-bold text-white leading-[1.05] mb-6 anim-up">
      Arrive in Pure<br>
      <em class="text-gold not-italic">Elegance</em>
    </h1>

    <p class="text-lg md:text-xl text-gray-400 max-w-2xl mx-auto mb-10 leading-relaxed anim-up" style="animation-delay:.15s">
      Atlanta&rsquo;s most trusted luxury transportation service. Professional chauffeurs,
      immaculate vehicles, and seamless experiences &mdash; every mile, every time.
    </p>

    <div class="flex flex-col sm:flex-row gap-4 justify-center anim-up" style="animation-delay:.3s">
      <a href="booking.html" class="btn-gold px-10 py-4">Reserve Your Ride &rarr;</a>
      <a href="fleet.html"   class="btn-outline px-10 py-4">Explore Our Fleet</a>
    </div>

    <div class="mt-20 flex flex-wrap justify-center gap-10 md:gap-20 anim-up" style="animation-delay:.45s">
      <div class="stat-item"><span class="stat-num">15+</span><span class="stat-label">Years of Service</span></div>
      <div class="stat-item"><span class="stat-num">50k+</span><span class="stat-label">Rides Completed</span></div>
      <div class="stat-item"><span class="stat-num">25+</span><span class="stat-label">Luxury Vehicles</span></div>
      <div class="stat-item"><span class="stat-num">4.9 &#9733;</span><span class="stat-label">Client Rating</span></div>
    </div>
  </div>

  <div class="absolute bottom-8 left-1/2 -translate-x-1/2 scroll-hint flex flex-col items-center gap-2">
    <span class="text-gold text-[0.6rem] tracking-[0.4em] uppercase">Scroll</span>
    <div class="w-px h-10 bg-gradient-to-b from-gold to-transparent"></div>
  </div>
</section>

<!-- SERVICES PREVIEW -->
<section id="services" class="py-24 px-4">
  <div class="max-w-7xl mx-auto">
    <div class="text-center mb-16 reveal">
      <span class="section-label">What We Offer</span>
      <h2 class="section-heading">Tailored for <em class="text-gold not-italic">Every Occasion</em></h2>
      <div class="gold-bar"></div>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      <a href="services.html#airport" class="service-card reveal">
        <div class="service-icon">&#9992;</div>
        <h3 class="service-title">Airport Transfer</h3>
        <p class="service-desc">Seamless pickups and drop-offs at Hartsfield-Jackson. Flight tracking included &mdash; we adjust for delays automatically.</p>
        <span class="service-link">Learn More &rarr;</span>
      </a>
      <a href="services.html#corporate" class="service-card reveal" style="animation-delay:.1s">
        <div class="service-icon">&#128188;</div>
        <h3 class="service-title">Corporate Travel</h3>
        <p class="service-desc">First-class executive transport for board meetings, roadshows, and VIP clients. Absolute discretion guaranteed.</p>
        <span class="service-link">Learn More &rarr;</span>
      </a>
      <a href="services.html#weddings" class="service-card reveal" style="animation-delay:.2s">
        <div class="service-icon">&#128141;</div>
        <h3 class="service-title">Weddings</h3>
        <p class="service-desc">Make your perfect day unforgettable. Decorated vehicles, red-carpet treatment, and full coordination for your party.</p>
        <span class="service-link">Learn More &rarr;</span>
      </a>
      <a href="services.html#events" class="service-card reveal" style="animation-delay:.3s">
        <div class="service-icon">&#127917;</div>
        <h3 class="service-title">Events &amp; Concerts</h3>
        <p class="service-desc">Arrive as a group in pure style. Stretch limos, party sprinters, and door-to-door convenience for any event.</p>
        <span class="service-link">Learn More &rarr;</span>
      </a>
    </div>
  </div>
</section>

<!-- WHY CHOOSE US -->
<section id="why-us" class="py-24 px-4 bg-d2">
  <div class="max-w-7xl mx-auto">
    <div class="text-center mb-16 reveal">
      <span class="section-label">The Prestige Difference</span>
      <h2 class="section-heading">Why Atlanta Chooses <em class="text-gold not-italic">Prestige</em></h2>
      <div class="gold-bar"></div>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      <div class="why-card reveal"><div class="why-icon">&#9201;</div><h3 class="why-title">Punctuality Guaranteed</h3><p class="why-desc">We monitor flights, track traffic, and dispatch early. Your time is our highest priority &mdash; always.</p></div>
      <div class="why-card reveal" style="animation-delay:.1s"><div class="why-icon">&#128737;</div><h3 class="why-title">Background-Checked Chauffeurs</h3><p class="why-desc">Every driver is professionally licensed, extensively vetted, and committed to five-star service standards.</p></div>
      <div class="why-card reveal" style="animation-delay:.2s"><div class="why-icon">&#128663;</div><h3 class="why-title">Immaculate Fleet</h3><p class="why-desc">Late-model vehicles meticulously maintained and detailed before every reservation &mdash; inside and out.</p></div>
      <div class="why-card reveal" style="animation-delay:.1s"><div class="why-icon">&#128241;</div><h3 class="why-title">Easy Booking &amp; Tracking</h3><p class="why-desc">Book online in minutes, receive instant confirmation, and track your chauffeur&rsquo;s location in real time.</p></div>
      <div class="why-card reveal" style="animation-delay:.2s"><div class="why-icon">&#128274;</div><h3 class="why-title">Privacy &amp; Discretion</h3><p class="why-desc">Absolute confidentiality for executives, celebrities, and high-profile clients. Your privacy matters.</p></div>
      <div class="why-card reveal" style="animation-delay:.3s"><div class="why-icon">&#11088;</div><h3 class="why-title">24/7 Concierge Support</h3><p class="why-desc">Our dedicated team is available around the clock to assist with any request, any hour of the day.</p></div>
    </div>
  </div>
</section>

<!-- FLEET PREVIEW -->
<section id="fleet-preview" class="py-24 px-4">
  <div class="max-w-7xl mx-auto">
    <div class="text-center mb-16 reveal">
      <span class="section-label">Our Fleet</span>
      <h2 class="section-heading">The Finest <em class="text-gold not-italic">Vehicles</em> in Atlanta</h2>
      <div class="gold-bar"></div>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">

      <div class="fleet-card reveal">
        <div class="fleet-img-wrap">
          <img src="https://placehold.co/800x500/141414/c9a84c?text=Mercedes-Benz+S-Class"
               alt="Gleaming black Mercedes-Benz S-Class luxury sedan with tinted windows parked at a five-star hotel entrance under golden lighting"
               class="fleet-img" loading="lazy">
        </div>
        <div class="fleet-info">
          <span class="fleet-cat">Executive Sedan</span>
          <h3 class="fleet-name">Mercedes-Benz S-Class</h3>
          <p class="fleet-desc">The pinnacle of executive travel. Nappa leather interior, Burmester audio, and whisper-quiet ride quality.</p>
          <div class="fleet-specs"><span>&#128100; 3 Passengers</span><span>&#128230; 3 Bags</span><span>WiFi</span></div>
          <a href="booking.html" class="btn-gold-sm mt-5 inline-block">Book This Vehicle</a>
        </div>
      </div>

      <div class="fleet-card reveal" style="animation-delay:.15s">
        <div class="fleet-img-wrap">
          <img src="https://placehold.co/800x500/141414/c9a84c?text=Cadillac+Escalade+ESV"
               alt="Midnight black Cadillac Escalade ESV luxury SUV with chrome accents and tinted windows, rear doors open revealing plush captain seating"
               class="fleet-img" loading="lazy">
        </div>
        <div class="fleet-info">
          <span class="fleet-cat">Executive SUV</span>
          <h3 class="fleet-name">Cadillac Escalade ESV</h3>
          <p class="fleet-desc">Commanding presence meets supreme comfort. Ideal for families, groups, and executives with substantial luggage.</p>
          <div class="fleet-specs"><span>&#128100; 6 Passengers</span><span>&#128230; 6 Bags</span><span>WiFi</span></div>
          <a href="booking.html" class="btn-gold-sm mt-5 inline-block">Book This Vehicle</a>
        </div>
      </div>

      <div class="fleet-card reveal" style="animation-delay:.3s">
        <div class="fleet-img-wrap">
          <img src="https://placehold.co/800x500/141414/c9a84c?text=Mercedes+Sprinter+VIP"
               alt="Luxury black Mercedes-Benz Sprinter van with privacy windows, converted interior featuring captain chairs, ambient lighting, and entertainment screens"
               class="fleet-img" loading="lazy">
        </div>
        <div class="fleet-info">
          <span class="fleet-cat">Luxury Sprinter</span>
          <h3 class="fleet-name">Mercedes-Benz Sprinter VIP</h3>
          <p class="fleet-desc">Spacious, stylish group transport. Perfect for wedding parties, corporate groups, or concert outings.</p>
          <div class="fleet-specs"><span>&#128100; 14 Passengers</span><span>&#128230; Large Cargo</span><span>WiFi</span></div>
          <a href="booking.html" class="btn-gold-sm mt-5 inline-block">Book This Vehicle</a>
        </div>
      </div>

    </div>
    <div class="text-center mt-12 reveal">
      <a href="fleet.html" class="btn-outline px-10 py-4">View Full Fleet &rarr;</a>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section id="testimonials" class="py-24 px-4 bg-d2">
  <div class="max-w-7xl mx-auto">
    <div class="text-center mb-16 reveal">
      <span class="section-label">Client Experiences</span>
      <h2 class="section-heading">Words from Our <em class="text-gold not-italic">Clients</em></h2>
      <div class="gold-bar"></div>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">

      <div class="testimonial-card reveal">
        <div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
        <blockquote class="testi-quote">"I fly into Atlanta every week for meetings. Prestige is the only service I trust. The S-Class was spotless, the driver was early, and my bags were in the trunk before I reached the curb. Absolute perfection."</blockquote>
        <div class="testi-author">
          <img src="https://placehold.co/60x60/1c1c1c/c9a84c?text=MR" alt="Portrait of Michael R., Fortune 500 Senior VP client" class="author-avatar">
          <div><p class="author-name">Michael R.</p><p class="author-role">Senior VP, Fortune 500 Company</p></div>
        </div>
      </div>

      <div class="testimonial-card reveal" style="animation-delay:.15s">
        <div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
        <blockquote class="testi-quote">"We booked four Sprinters for our wedding party and it was flawless. Vehicles were decorated exactly as requested, everyone arrived together, and we felt like absolute royalty. Worth every single penny."</blockquote>
        <div class="testi-author">
          <img src="https://placehold.co/60x60/1c1c1c/c9a84c?text=SL" alt="Portrait of Sarah L., bride and wedding planner client" class="author-avatar">
          <div><p class="author-name">Sarah L.</p><p class="author-role">Bride &amp; Wedding Planner</p></div>
        </div>
      </div>

      <div class="testimonial-card reveal" style="animation-delay:.3s">
        <div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
        <blockquote class="testi-quote">"Our group of twelve booked the stretch limo for a Drake concert. Best decision we made! The party started on the way there. Driver was amazing, limo was stocked, and the night was unforgettable."</blockquote>
        <div class="testi-author">
          <img src="https://placehold.co/60x60/1c1c1c/c9a84c?text=JT" alt="Portrait of Jordan T., concert group booking client" class="author-avatar">
          <div><p class="author-name">Jordan T.</p><p class="author-role">Group Events Organizer</p></div>
        </div>
      </div>

    </div>
  </div>
</section>

<!-- CTA BANNER -->
<section class="py-24 px-4 cta-section">
  <div class="max-w-3xl mx-auto text-center reveal">
    <span class="section-label">Ready to Ride?</span>
    <h2 class="section-heading text-white">Your Luxury Experience Awaits</h2>
    <div class="gold-bar"></div>
    <p class="text-gray-300 mt-6 mb-10 text-lg">
      Reserve your ride today and discover why Atlanta&rsquo;s finest clients have trusted Prestige Limousine for over 15 years.
    </p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      <a href="booking.html" class="btn-gold px-10 py-4">Book Your Ride Now</a>
      <a href="tel:+14045550100" class="btn-outline px-10 py-4">Call: (404) 555-0100</a>
    </div>
  </div>
</section>

{FOOTER}
<script src="js/script.js"></script>
</body>
</html>'''

# ─── services.html ────────────────────────────────────────────────────────────

def get_services():
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head("Services")}
</head>
<body class="bg-dark font-inter antialiased">

{nav("services")}

<!-- PAGE HERO -->
<section class="mini-hero bg-d2 border-b border-gold/20">
  <div class="max-w-7xl mx-auto px-6 lg:px-8 text-center">
    <span class="section-label">What We Do</span>
    <h1 class="section-heading mt-2">Our <em class="text-gold not-italic">Services</em></h1>
    <div class="gold-bar"></div>
    <p class="text-gray-400 mt-6 max-w-xl mx-auto text-sm leading-relaxed">
      From single executive pickups to multi-vehicle wedding fleets, we have the perfect solution for every occasion.
    </p>
  </div>
</section>

<!-- AIRPORT TRANSFER -->
<section id="airport" class="py-24 px-4">
  <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
    <div class="reveal">
      <img src="https://placehold.co/700x480/141414/c9a84c?text=Airport+Transfer"
           alt="Black Mercedes S-Class waiting curbside at Hartsfield-Jackson Atlanta International Airport arrivals terminal, driver holding a name sign under warm overhead lighting"
           class="rounded-sm w-full border border-gold/15">
    </div>
    <div class="reveal" style="animation-delay:.15s">
      <span class="section-label">Case Study &mdash; Executive Travel</span>
      <h2 class="section-heading mt-1">Airport <em class="text-gold not-italic">Transfers</em></h2>
      <div class="gold-bar" style="margin-left:0"></div>
      <p class="text-gray-400 mt-6 leading-relaxed">
        Michael arrives at Hartsfield-Jackson at 11 PM after a long international flight. Before he even reaches baggage claim, his Prestige chauffeur is waiting &mdash; suited, holding a personalized sign, ready to handle every bag.
      </p>
      <p class="text-gray-400 mt-4 leading-relaxed">
        No waiting, no stress. The S-Class is climate-controlled, bottled water is chilled, and a seamless ride to his downtown hotel takes 22 minutes. This is what every airport transfer should feel like.
      </p>
      <ul class="mt-6 space-y-3">
        <li class="check-item">&#10003; Real-time flight tracking &mdash; we adjust for any delay</li>
        <li class="check-item">&#10003; Meet-and-greet service at the arrivals gate</li>
        <li class="check-item">&#10003; Complimentary wait time (up to 60 minutes)</li>
        <li class="check-item">&#10003; All Atlanta-area airports serviced</li>
      </ul>
      <a href="booking.html" class="btn-gold inline-block mt-8 px-8 py-3">Book Airport Transfer</a>
    </div>
  </div>
</section>

<!-- CORPORATE -->
<section id="corporate" class="py-24 px-4 bg-d2">
  <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
    <div class="reveal order-2 lg:order-1">
      <span class="section-label">Executive &amp; Corporate</span>
      <h2 class="section-heading mt-1">Corporate <em class="text-gold not-italic">Travel</em></h2>
      <div class="gold-bar" style="margin-left:0"></div>
      <p class="text-gray-400 mt-6 leading-relaxed">
        For C-suite executives, board members, and high-value client visits, only the finest transportation will do. Our corporate accounts receive dedicated account managers, priority dispatch, and monthly consolidated billing.
      </p>
      <p class="text-gray-400 mt-4 leading-relaxed">
        Whether it&rsquo;s a roadshow across Atlanta, transporting overseas investors, or a discreet pickup after a private dinner, our chauffeurs are trained in professional etiquette and total confidentiality.
      </p>
      <ul class="mt-6 space-y-3">
        <li class="check-item">&#10003; Dedicated corporate account management</li>
        <li class="check-item">&#10003; Priority booking and flexible scheduling</li>
        <li class="check-item">&#10003; Monthly billing &amp; detailed invoicing</li>
        <li class="check-item">&#10003; NDA-ready chauffeurs for sensitive meetings</li>
      </ul>
      <a href="booking.html" class="btn-gold inline-block mt-8 px-8 py-3">Request Corporate Quote</a>
    </div>
    <div class="reveal order-1 lg:order-2" style="animation-delay:.15s">
      <img src="https://placehold.co/700x480/141414/c9a84c?text=Corporate+Travel"
           alt="Suited executive stepping into a black Cadillac Escalade outside a glass office tower, briefcase in hand, chauffeur holding the rear door open"
           class="rounded-sm w-full border border-gold/15">
    </div>
  </div>
</section>

<!-- WEDDINGS -->
<section id="weddings" class="py-24 px-4">
  <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
    <div class="reveal">
      <img src="https://placehold.co/700x480/141414/c9a84c?text=Wedding+Fleet"
           alt="Fleet of four identical white Mercedes Sprinters decorated with floral arrangements parked elegantly outside a historic Atlanta wedding venue at golden hour"
           class="rounded-sm w-full border border-gold/15">
    </div>
    <div class="reveal" style="animation-delay:.15s">
      <span class="section-label">Case Study &mdash; Wedding Planner</span>
      <h2 class="section-heading mt-1">Wedding <em class="text-gold not-italic">Transportation</em></h2>
      <div class="gold-bar" style="margin-left:0"></div>
      <p class="text-gray-400 mt-6 leading-relaxed">
        Sarah is coordinating a 120-guest wedding and needs four Sprinters to shuttle guests between the ceremony venue and reception hall. She calls Prestige, and within hours has a full coordination plan, decorated vehicles, and guaranteed on-time departures.
      </p>
      <p class="text-gray-400 mt-4 leading-relaxed">
        On the day, every Sprinter arrives spotless with white floral d&eacute;cor. Guests board feeling like VIPs. The bride&rsquo;s vintage Rolls Royce-style arrival is the talk of the evening.
      </p>
      <ul class="mt-6 space-y-3">
        <li class="check-item">&#10003; Custom vehicle decorations included</li>
        <li class="check-item">&#10003; Multi-vehicle coordination for entire parties</li>
        <li class="check-item">&#10003; Bridal party sedan &amp; guest shuttle packages</li>
        <li class="check-item">&#10003; Red-carpet arrival experiences</li>
      </ul>
      <a href="booking.html" class="btn-gold inline-block mt-8 px-8 py-3">Plan Wedding Transport</a>
    </div>
  </div>
</section>

<!-- EVENTS & CONCERTS -->
<section id="events" class="py-24 px-4 bg-d2">
  <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
    <div class="reveal order-2 lg:order-1">
      <span class="section-label">Case Study &mdash; Group Concert Night</span>
      <h2 class="section-heading mt-1">Events &amp; <em class="text-gold not-italic">Concerts</em></h2>
      <div class="gold-bar" style="margin-left:0"></div>
      <p class="text-gray-400 mt-6 leading-relaxed">
        Jordan and 11 friends are headed to a sold-out concert at State Farm Arena. Instead of Uber surge pricing and parking nightmares, they book our 12-passenger stretch limousine. The party starts the moment they step inside.
      </p>
      <p class="text-gray-400 mt-4 leading-relaxed">
        Champagne chilled, Bluetooth connected to their playlist, and a designated driver means everyone enjoys the night fully. After the show, their chauffeur is waiting at the agreed pickup point &mdash; no scrambling, no stress.
      </p>
      <ul class="mt-6 space-y-3">
        <li class="check-item">&#10003; Stretch limos for groups up to 20</li>
        <li class="check-item">&#10003; Complimentary champagne &amp; amenities on request</li>
        <li class="check-item">&#10003; Post-event pickup coordination</li>
        <li class="check-item">&#10003; Sporting events, galas, proms &amp; more</li>
      </ul>
      <a href="booking.html" class="btn-gold inline-block mt-8 px-8 py-3">Book Event Transport</a>
    </div>
    <div class="reveal order-1 lg:order-2" style="animation-delay:.15s">
      <img src="https://placehold.co/700x480/141414/c9a84c?text=Concert+Stretch+Limo"
           alt="Long black stretch limousine parked outside State Farm Arena in Atlanta at night, neon lights reflecting on its polished exterior, group of friends stepping out in formal attire"
           class="rounded-sm w-full border border-gold/15">
    </div>
  </div>
</section>

<!-- CTA -->
<section class="py-20 px-4 cta-section">
  <div class="max-w-3xl mx-auto text-center reveal">
    <h2 class="section-heading">Every Ride, <em class="text-gold not-italic">Exceptional</em></h2>
    <div class="gold-bar"></div>
    <p class="text-gray-300 mt-6 mb-10">Contact us to discuss your specific transportation needs. We tailor every booking to your exact requirements.</p>
    <a href="booking.html" class="btn-gold px-10 py-4">Get a Custom Quote</a>
  </div>
</section>

{FOOTER}
<script src="js/script.js"></script>
</body>
</html>'''

# ─── fleet.html ───────────────────────────────────────────────────────────────

def get_fleet():
    vehicles = [
        ("sedans",    "Luxury Sedans",        "Mercedes-Benz S-Class",   "3", "3", "The gold standard in executive sedans. Heated massage seats, Burmester surround sound, and a ride so smooth you&rsquo;ll forget you&rsquo;re on Atlanta&rsquo;s roads."),
        ("sedans",    "Luxury Sedans",        "BMW 7 Series",            "3", "3", "Ultra-modern interior with gesture control, rear executive lounge seating, and advanced driver-assist technology for maximum peace of mind."),
        ("suvs",      "Executive SUVs",       "Cadillac Escalade ESV",   "6", "6", "The icon of American luxury. Commanding road presence, spacious third-row seating, and a refined interior that impresses every passenger."),
        ("suvs",      "Executive SUVs",       "Lincoln Navigator L",     "6", "6", "Extended wheelbase Navigator delivers class-leading rear legroom, reclining second-row seats, and a serene, noise-isolated cabin."),
        ("sprinters", "Luxury Sprinters",     "Mercedes Sprinter VIP",   "14","Cargo","Custom-converted interior with captain chairs, ambient LED lighting, Bluetooth audio, and USB charging at every seat."),
        ("stretch",   "Stretch Limousines",   "Lincoln Stretch Limo",    "10","N/A", "Our party flagship. Full bar setup, privacy divider, mood lighting, premium sound system, and room enough to start the celebration on the way there."),
    ]

    cards = ''
    for anchor, cat, name, pax, bags, desc in vehicles:
        cards += f'''
      <div class="fleet-card reveal" id="{anchor}">
        <div class="fleet-img-wrap">
          <img src="https://placehold.co/800x500/141414/c9a84c?text={name.replace(" ", "+")}"
               alt="Professional photograph of a {name} luxury vehicle in midnight black with tinted windows, showcasing its elegant lines and premium finish"
               class="fleet-img" loading="lazy">
        </div>
        <div class="fleet-info">
          <span class="fleet-cat">{cat}</span>
          <h3 class="fleet-name">{name}</h3>
          <p class="fleet-desc">{desc}</p>
          <div class="fleet-specs">
            <span>&#128100; {pax} Passengers</span>
            <span>&#128230; {bags} Bags</span>
            <span>WiFi</span>
            <span>Climate Control</span>
          </div>
          <a href="booking.html" class="btn-gold-sm mt-5 inline-block">Reserve Now</a>
        </div>
      </div>'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head("Fleet")}
</head>
<body class="bg-dark font-inter antialiased">

{nav("fleet")}

<section class="mini-hero bg-d2 border-b border-gold/20">
  <div class="max-w-7xl mx-auto px-6 lg:px-8 text-center">
    <span class="section-label">Explore Our Vehicles</span>
    <h1 class="section-heading mt-2">Our <em class="text-gold not-italic">Fleet</em></h1>
    <div class="gold-bar"></div>
    <p class="text-gray-400 mt-6 max-w-xl mx-auto text-sm leading-relaxed">
      Every vehicle in our fleet is late-model, impeccably maintained, and fully detailed before every reservation.
    </p>
  </div>
</section>

<section class="py-24 px-4">
  <div class="max-w-7xl mx-auto">

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      {cards}
    </div>

    <!-- Fleet Features -->
    <div class="mt-20 reveal">
      <div class="text-center mb-12">
        <span class="section-label">Standard in Every Vehicle</span>
        <h2 class="section-heading">Fleet <em class="text-gold not-italic">Amenities</em></h2>
        <div class="gold-bar"></div>
      </div>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-6">
        <div class="amenity-card">&#128273; <span>Leather Seating</span></div>
        <div class="amenity-card">&#128246; <span>WiFi Hotspot</span></div>
        <div class="amenity-card">&#128267; <span>USB Charging</span></div>
        <div class="amenity-card">&#127777; <span>Climate Control</span></div>
        <div class="amenity-card">&#127981; <span>Privacy Glass</span></div>
        <div class="amenity-card">&#128250; <span>Entertainment</span></div>
        <div class="amenity-card">&#128336; <span>Flight Tracking</span></div>
        <div class="amenity-card">&#128137; <span>Refreshments</span></div>
      </div>
    </div>
  </div>
</section>

<section class="py-20 px-4 cta-section">
  <div class="max-w-3xl mx-auto text-center reveal">
    <h2 class="section-heading">Not Sure Which Vehicle?</h2>
    <div class="gold-bar"></div>
    <p class="text-gray-300 mt-6 mb-10">Our reservation specialists will recommend the perfect vehicle based on your group size, occasion, and preferences.</p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      <a href="booking.html" class="btn-gold px-10 py-4">Make a Reservation</a>
      <a href="tel:+14045550100" class="btn-outline px-10 py-4">Call Us Now</a>
    </div>
  </div>
</section>

{FOOTER}
<script src="js/script.js"></script>
</body>
</html>'''

# ─── booking.html ─────────────────────────────────────────────────────────────

def get_booking():
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head("Book a Ride")}
</head>
<body class="bg-dark font-inter antialiased">

{nav("booking")}

<section class="mini-hero bg-d2 border-b border-gold/20">
  <div class="max-w-7xl mx-auto px-6 lg:px-8 text-center">
    <span class="section-label">Reservations</span>
    <h1 class="section-heading mt-2">Book Your <em class="text-gold not-italic">Ride</em></h1>
    <div class="gold-bar"></div>
    <p class="text-gray-400 mt-6 max-w-xl mx-auto text-sm leading-relaxed">
      Complete the form below and a reservation specialist will confirm your booking within 30 minutes.
    </p>
  </div>
</section>

<section class="py-24 px-4">
  <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-3 gap-12">

    <!-- Form -->
    <div class="lg:col-span-2 reveal">
      <div class="bg-d2 border border-gold/15 rounded-sm p-8">
        <h2 class="font-playfair text-2xl text-white font-bold mb-8">Reservation Details</h2>

        <!-- Success message (hidden) -->
        <div id="form-success" class="hidden bg-green-900/30 border border-green-500/40 rounded-sm p-5 mb-6 text-green-300 text-sm">
          &#10003; Your reservation request has been received! A specialist will contact you within 30 minutes.
        </div>

        <form id="booking-form" novalidate>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-5">

            <div class="form-group">
              <label class="form-label" for="fname">First Name *</label>
              <input type="text" id="fname" name="first_name" class="form-input" placeholder="John" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="lname">Last Name *</label>
              <input type="text" id="lname" name="last_name" class="form-input" placeholder="Smith" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="email">Email Address *</label>
              <input type="email" id="email" name="email" class="form-input" placeholder="john@company.com" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="phone">Phone Number *</label>
              <input type="tel" id="phone" name="phone" class="form-input" placeholder="+1 (404) 000-0000" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="service">Service Type *</label>
              <select id="service" name="service" class="form-select" required>
                <option value="" disabled selected>Select a service&hellip;</option>
                <option>Airport Transfer</option>
                <option>Corporate Travel</option>
                <option>Wedding Transportation</option>
                <option>Concert / Event</option>
                <option>Hourly Charter</option>
                <option>Other</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="vehicle">Preferred Vehicle</label>
              <select id="vehicle" name="vehicle" class="form-select">
                <option value="" disabled selected>Select a vehicle&hellip;</option>
                <option>Mercedes-Benz S-Class (Sedan)</option>
                <option>BMW 7 Series (Sedan)</option>
                <option>Cadillac Escalade ESV (SUV)</option>
                <option>Lincoln Navigator L (SUV)</option>
                <option>Mercedes Sprinter VIP (Van)</option>
                <option>Lincoln Stretch Limousine</option>
                <option>Help me choose</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="date">Pickup Date *</label>
              <input type="date" id="date" name="date" class="form-input" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="time">Pickup Time *</label>
              <input type="time" id="time" name="time" class="form-input" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="pickup">Pickup Location *</label>
              <input type="text" id="pickup" name="pickup" class="form-input" placeholder="Address or airport terminal" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="dropoff">Drop-off Location</label>
              <input type="text" id="dropoff" name="dropoff" class="form-input" placeholder="Address or hotel name">
            </div>
            <div class="form-group">
              <label class="form-label" for="passengers">Number of Passengers *</label>
              <select id="passengers" name="passengers" class="form-select" required>
                <option value="" disabled selected>Select&hellip;</option>
                <option>1</option><option>2</option><option>3</option><option>4</option>
                <option>5</option><option>6</option><option>7&ndash;10</option>
                <option>11&ndash;14</option><option>15+</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="flight">Flight Number (if applicable)</label>
              <input type="text" id="flight" name="flight" class="form-input" placeholder="e.g. DL1234">
            </div>

          </div>
          <div class="form-group mt-2">
            <label class="form-label" for="notes">Special Requests</label>
            <textarea id="notes" name="notes" class="form-textarea" placeholder="Child seat, specific amenities, decorations, multiple stops&hellip;"></textarea>
          </div>

          <button type="submit" class="btn-gold w-full py-4 text-base mt-4 font-semibold tracking-wide">
            Send Reservation Request &rarr;
          </button>
          <p class="text-gray-500 text-xs mt-3 text-center">
            We will confirm your booking by phone or email within 30 minutes.
          </p>
        </form>
      </div>
    </div>

    <!-- Contact sidebar -->
    <div class="space-y-6 reveal" style="animation-delay:.15s">

      <div class="bg-d2 border border-gold/15 rounded-sm p-6">
        <h3 class="font-playfair text-lg text-white font-bold mb-4">Contact Us Directly</h3>
        <ul class="space-y-4 text-sm">
          <li>
            <span class="block text-gold text-xs tracking-widest uppercase mb-1">Phone / WhatsApp</span>
            <a href="tel:+14045550100" class="text-white hover:text-gold transition-colors">+1 (404) 555-0100</a>
          </li>
          <li>
            <span class="block text-gold text-xs tracking-widest uppercase mb-1">Email</span>
            <a href="mailto:reservations@prestigelimo.com" class="text-white hover:text-gold transition-colors">reservations@prestigelimo.com</a>
          </li>
          <li>
            <span class="block text-gold text-xs tracking-widest uppercase mb-1">Service Area</span>
            <span class="text-gray-400">Atlanta Metro &amp; Surrounding Georgia</span>
          </li>
          <li>
            <span class="block text-gold text-xs tracking-widest uppercase mb-1">Availability</span>
            <span class="text-gray-400">24 Hours / 7 Days / 365 Days</span>
          </li>
        </ul>
      </div>

      <div class="bg-d2 border border-gold/15 rounded-sm p-6">
        <h3 class="font-playfair text-lg text-white font-bold mb-4">Frequently Asked Questions</h3>
        <div class="space-y-4 text-sm">
          <details class="faq-item">
            <summary class="faq-q">How far in advance should I book?</summary>
            <p class="faq-a">We recommend 24&ndash;48 hours for standard bookings. For weddings or large fleets, 2&ndash;4 weeks ahead ensures availability.</p>
          </details>
          <details class="faq-item">
            <summary class="faq-q">Do you track flights for airport pickups?</summary>
            <p class="faq-a">Yes. We monitor your flight in real time and adjust pickup accordingly &mdash; no extra charge.</p>
          </details>
          <details class="faq-item">
            <summary class="faq-q">What is your cancellation policy?</summary>
            <p class="faq-a">Free cancellation up to 4 hours before pickup. Late cancellations may incur a partial fee.</p>
          </details>
          <details class="faq-item">
            <summary class="faq-q">Are gratuities included?</summary>
            <p class="faq-a">Gratuity is not included in the quoted rate. 15&ndash;20% is customary and greatly appreciated.</p>
          </details>
        </div>
      </div>

    </div>
  </div>
</section>

{FOOTER}
<script src="js/script.js"></script>
</body>
</html>'''

# ─── css/style.css ────────────────────────────────────────────────────────────

def get_css():
    return '''/* Prestige Limousine — Custom Styles */

*,*::before,*::after {{ box-sizing:border-box; margin:0; padding:0; }}
html {{ scroll-behavior:smooth; }}
body {{ background:#0d0d0d; color:#f5f5f5; font-family:"Inter",sans-serif; line-height:1.6; overflow-x:hidden; }}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width:5px; }}
::-webkit-scrollbar-track {{ background:#0d0d0d; }}
::-webkit-scrollbar-thumb {{ background:#c9a84c; border-radius:3px; }}

/* ── Navbar ── */
#navbar {{ border-bottom:1px solid transparent; transition:background .35s,border-color .35s,backdrop-filter .35s; }}
#navbar.scrolled {{ background:rgba(13,13,13,.97); backdrop-filter:blur(14px); border-color:rgba(201,168,76,.18); }}

/* ── Hamburger ── */
.hamburger {{ display:block; width:22px; height:2px; background:#c9a84c; border-radius:1px; transition:all .3s; }}

/* ── Nav links ── */
.nav-link {{ color:#9ca3af; text-decoration:none; transition:color .2s; padding-bottom:3px; position:relative; }}
.nav-link:hover,.nav-link.active {{ color:#c9a84c; }}
.nav-link.active::after {{ content:""; position:absolute; bottom:0; left:0; right:0; height:1px; background:#c9a84c; }}

/* ── Buttons ── */
.btn-gold {{ display:inline-block; background:#c9a84c; color:#0d0d0d; font-weight:700; letter-spacing:.06em; text-decoration:none; border-radius:2px; transition:background .2s,transform .2s; }}
.btn-gold:hover {{ background:#e8c97a; transform:translateY(-1px); }}
.btn-gold-sm {{ display:inline-block; background:#c9a84c; color:#0d0d0d; font-size:.8rem; font-weight:700; letter-spacing:.04em; padding:.5rem 1.25rem; border-radius:2px; text-decoration:none; transition:background .2s; }}
.btn-gold-sm:hover {{ background:#e8c97a; }}
.btn-outline {{ display:inline-block; border:1px solid #c9a84c; color:#c9a84c; font-weight:700; letter-spacing:.06em; text-decoration:none; border-radius:2px; transition:background .2s,color .2s; }}
.btn-outline:hover {{ background:#c9a84c; color:#0d0d0d; }}

/* ── Section typography ── */
.section-label {{ display:block; font-size:.7rem; color:#c9a84c; letter-spacing:.45em; text-transform:uppercase; margin-bottom:.75rem; }}
.section-heading {{ font-family:"Playfair Display",serif; font-size:clamp(1.8rem,5vw,3rem); font-weight:700; color:#fff; line-height:1.2; }}
.gold-bar {{ width:60px; height:2px; background:linear-gradient(90deg,transparent,#c9a84c,transparent); margin:1.25rem auto 0; }}

/* ── Hero ── */
.hero-bg {{ background:radial-gradient(ellipse at 50% 0%,#1a1208 0%,#0d0d0d 70%); }}
.hero-grid {{ background-image:linear-gradient(rgba(201,168,76,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(201,168,76,.04) 1px,transparent 1px); background-size:60px 60px; }}

/* ── Stats ── */
.stat-item {{ text-align:center; }}
.stat-num {{ display:block; font-family:"Playfair Display",serif; font-size:2rem; font-weight:700; color:#c9a84c; line-height:1; }}
.stat-label {{ display:block; font-size:.6rem; color:#6b7280; letter-spacing:.3em; text-transform:uppercase; margin-top:.4rem; }}

/* ── Scroll hint ── */
.scroll-hint {{ opacity:.7; animation:floatY 2s ease-in-out infinite; }}
@keyframes floatY {{ 0%,100% {{ transform:translateX(-50%) translateY(0); }} 50% {{ transform:translateX(-50%) translateY(7px); }} }}

/* ── Service cards ── */
.service-card {{ display:block; background:#141414; border:1px solid rgba(201,168,76,.15); border-radius:4px; padding:2rem; text-decoration:none; transition:transform .3s,border-color .3s,background .3s; }}
.service-card:hover {{ transform:translateY(-6px); border-color:rgba(201,168,76,.45); background:#1a1a1a; }}
.service-icon {{ font-size:2rem; margin-bottom:1rem; }}
.service-title {{ font-family:"Playfair Display",serif; font-size:1.15rem; font-weight:700; color:#fff; margin-bottom:.6rem; }}
.service-desc {{ font-size:.875rem; color:#9ca3af; line-height:1.7; margin-bottom:1rem; }}
.service-link {{ font-size:.8rem; color:#c9a84c; font-weight:600; letter-spacing:.05em; }}

/* ── Why cards ── */
.why-card {{ background:#0d0d0d; border:1px solid rgba(201,168,76,.1); border-radius:4px; padding:2rem; transition:border-color .3s,transform .3s; }}
.why-card:hover {{ border-color:rgba(201,168,76,.35); transform:translateY(-4px); }}
.why-icon {{ font-size:1.75rem; margin-bottom:1rem; }}
.why-title {{ font-family:"Playfair Display",serif; font-size:1.05rem; font-weight:700; color:#fff; margin-bottom:.5rem; }}
.why-desc {{ font-size:.875rem; color:#9ca3af; line-height:1.7; }}

/* ── Fleet cards ── */
.fleet-card {{ background:#141414; border:1px solid rgba(201,168,76,.15); border-radius:4px; overflow:hidden; transition:transform .3s,border-color .3s; }}
.fleet-card:hover {{ transform:translateY(-6px); border-color:rgba(201,168,76,.4); }}
.fleet-img-wrap {{ overflow:hidden; }}
.fleet-img {{ width:100%; height:220px; object-fit:cover; transition:transform .4s; }}
.fleet-card:hover .fleet-img {{ transform:scale(1.05); }}
.fleet-info {{ padding:1.5rem; }}
.fleet-cat {{ display:inline-block; font-size:.62rem; color:#c9a84c; letter-spacing:.32em; text-transform:uppercase; margin-bottom:.4rem; }}
.fleet-name {{ font-family:"Playfair Display",serif; font-size:1.15rem; font-weight:700; color:#fff; margin-bottom:.5rem; }}
.fleet-desc {{ font-size:.85rem; color:#9ca3af; line-height:1.7; margin-bottom:1rem; }}
.fleet-specs {{ display:flex; gap:.6rem; flex-wrap:wrap; font-size:.72rem; color:#6b7280; }}

/* ── Testimonials ── */
.testimonial-card {{ background:#141414; border:1px solid rgba(201,168,76,.15); border-radius:4px; padding:2rem; transition:border-color .3s; }}
.testimonial-card:hover {{ border-color:rgba(201,168,76,.4); }}
.stars {{ color:#c9a84c; font-size:1rem; letter-spacing:.12em; margin-bottom:1rem; }}
.testi-quote {{ font-size:.875rem; color:#d1d5db; line-height:1.8; font-style:italic; margin-bottom:1.5rem; }}
.testi-author {{ display:flex; align-items:center; gap:.75rem; }}
.author-avatar {{ width:48px; height:48px; border-radius:50%; border:2px solid rgba(201,168,76,.4); object-fit:cover; }}
.author-name {{ font-size:.875rem; font-weight:600; color:#fff; }}
.author-role {{ font-size:.72rem; color:#6b7280; }}

/* ── CTA section ── */
.cta-section {{ background:linear-gradient(135deg,#141414 0%,#1a1208 50%,#141414 100%); border-top:1px solid rgba(201,168,76,.2); border-bottom:1px solid rgba(201,168,76,.2); }}

/* ── Footer ── */
.footer-heading {{ font-family:"Playfair Display",serif; font-size:.8rem; font-weight:700; color:#c9a84c; text-transform:uppercase; letter-spacing:.12em; margin-bottom:1rem; }}
.footer-link {{ color:#9ca3af; text-decoration:none; transition:color .2s; }}
.footer-link:hover {{ color:#c9a84c; }}
.social-btn {{ display:inline-flex; align-items:center; justify-content:center; width:34px; height:34px; border:1px solid rgba(201,168,76,.3); color:#c9a84c; font-weight:700; font-size:.85rem; text-decoration:none; border-radius:2px; transition:background .2s,border-color .2s; }}
.social-btn:hover {{ background:rgba(201,168,76,.15); border-color:#c9a84c; }}

/* ── Page mini-hero ── */
.mini-hero {{ padding:8rem 1rem 4rem; }}

/* ── Services page ── */
.check-item {{ display:flex; align-items:flex-start; gap:.6rem; font-size:.875rem; color:#d1d5db; }}
.check-item::before {{ content:none; }}

/* ── Fleet amenity cards ── */
.amenity-card {{ background:#141414; border:1px solid rgba(201,168,76,.12); border-radius:4px; padding:1.25rem; text-align:center; font-size:.8rem; color:#a8a8a8; display:flex; flex-direction:column; align-items:center; gap:.5rem; transition:border-color .3s; }}
.amenity-card:hover {{ border-color:rgba(201,168,76,.35); color:#c9a84c; }}

/* ── Booking form ── */
.form-group {{ margin-bottom:1.1rem; }}
.form-label {{ display:block; font-size:.7rem; color:#c9a84c; letter-spacing:.12em; text-transform:uppercase; margin-bottom:.45rem; }}
.form-input,.form-select,.form-textarea {{ width:100%; background:#1c1c1c; border:1px solid rgba(201,168,76,.2); color:#f5f5f5; padding:.75rem 1rem; border-radius:2px; font-family:"Inter",sans-serif; font-size:.9rem; transition:border-color .2s; }}
.form-input:focus,.form-select:focus,.form-textarea:focus {{ outline:none; border-color:#c9a84c; }}
.form-select {{ cursor:pointer; }}
.form-textarea {{ resize:vertical; min-height:110px; }}
.form-select option {{ background:#1c1c1c; }}

/* ── FAQ ── */
.faq-item {{ border-bottom:1px solid rgba(201,168,76,.1); padding:.75rem 0; }}
.faq-q {{ cursor:pointer; color:#fff; font-size:.875rem; list-style:none; display:flex; justify-content:space-between; align-items:center; }}
.faq-q::after {{ content:"▾"; color:#c9a84c; font-size:.75rem; }}
details[open] .faq-q::after {{ content:"▴"; }}
.faq-a {{ color:#9ca3af; font-size:.8rem; margin-top:.5rem; line-height:1.7; }}

/* ── Reveal animations ── */
.reveal {{ opacity:0; transform:translateY(22px); transition:opacity .7s ease,transform .7s ease; }}
.reveal.visible {{ opacity:1; transform:none; }}

/* ── Hero entrance animations ── */
@keyframes fadeUp {{ from {{ opacity:0; transform:translateY(36px); }} to {{ opacity:1; transform:none; }} }}
.anim-fade {{ animation:fadeUp .8s ease forwards; }}
.anim-up {{ opacity:0; animation:fadeUp .8s ease forwards; animation-fill-mode:both; }}
'''.replace('{{', '{').replace('}}', '}')

# ─── js/script.js ─────────────────────────────────────────────────────────────

def get_js():
    return '''/* Prestige Limousine — Main Script */

// ── Navbar scroll effect ──
const navbar = document.getElementById('navbar');
function onScroll() {
  if (navbar) navbar.classList.toggle('scrolled', window.scrollY > 60);
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// ── Mobile menu toggle ──
const menuBtn = document.getElementById('menu-btn');
const mobileMenu = document.getElementById('mobile-menu');
if (menuBtn && mobileMenu) {
  menuBtn.addEventListener('click', () => {
    const hidden = mobileMenu.classList.toggle('hidden');
    menuBtn.setAttribute('aria-expanded', String(!hidden));
  });
}

// ── Scroll-reveal via IntersectionObserver ──
(function () {
  const els = document.querySelectorAll('.reveal');
  if (!els.length || !('IntersectionObserver' in window)) {
    els.forEach(el => el.classList.add('visible'));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('visible');
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  els.forEach(el => io.observe(el));
})();

// ── Smooth anchor scrolling ──
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const id = a.getAttribute('href').slice(1);
    const target = document.getElementById(id);
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ── Booking form ──
const form = document.getElementById('booking-form');
if (form) {
  form.addEventListener('submit', e => {
    e.preventDefault();
    const btn = form.querySelector('[type="submit"]');
    const orig = btn.textContent;
    btn.textContent = 'Sending…';
    btn.disabled = true;
    setTimeout(() => {
      const msg = document.getElementById('form-success');
      if (msg) msg.classList.remove('hidden');
      form.reset();
      btn.textContent = orig;
      btn.disabled = false;
      window.scrollTo({ top: form.offsetTop - 100, behavior: 'smooth' });
    }, 1200);
  });
}
'''

# ─── git init ─────────────────────────────────────────────────────────────────

def init_git():
    print('\n  Initializing git repository...')
    if os.path.exists(os.path.join(BASE, '.git')):
        print('  ✓  Git repo already exists — skipping init')
        return
    if run('git init') and run('git add .') and run('git commit -m "Initial commit: Prestige Limousine website"'):
        print('  ✓  Git repo initialized and initial commit created')
    else:
        print('  !  Git init failed — you can run it manually (see instructions below)')

# ─── deployment instructions ──────────────────────────────────────────────────

def print_instructions():
    print('''
╔══════════════════════════════════════════════════════════════════════════╗
║           PRESTIGE LIMOUSINE — SETUP COMPLETE                           ║
╚══════════════════════════════════════════════════════════════════════════╝

Files created:
  index.html        Home page
  services.html     Services page (Airport, Corporate, Weddings, Events)
  fleet.html        Fleet gallery (6 vehicles)
  booking.html      Reservation / Contact form
  css/style.css     Custom luxury styles
  js/script.js      Navbar, animations, form handling

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 1 — Push to GitHub
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  1. Go to https://github.com/new and create a repo named: prestige-limousine
     (keep it public, do NOT add README or .gitignore)

  2. Run these commands (replace YOUR_USERNAME):

     git remote add origin https://github.com/YOUR_USERNAME/prestige-limousine.git
     git branch -M main
     git push -u origin main

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 2a — Deploy to Vercel (Recommended, fastest)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  1. Go to https://vercel.com/new
  2. Click "Import Git Repository" and select prestige-limousine
  3. Framework Preset: leave as "Other" (plain HTML site)
  4. Click Deploy — your site is live in ~30 seconds

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 2b — Deploy to Netlify (Alternative)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Option A (Drag & Drop — no GitHub needed):
    1. Go to https://app.netlify.com/drop
    2. Drag your entire project folder into the browser window
    3. Your site is live instantly with a netlify.app URL

  Option B (GitHub deploy):
    1. Go to https://app.netlify.com/start
    2. Connect GitHub → select prestige-limousine
    3. Build command: leave blank  |  Publish directory: .
    4. Click Deploy Site

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  REPLACING PLACEHOLDER IMAGES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Every <img> tag has a detailed alt attribute describing the exact photo
  you should source. Search for "placehold.co" in any HTML file to find
  all placeholder images. Replace the src with your real photo path or URL.

  Recommended free photo sources:
    - https://unsplash.com  (search: limousine, luxury car, chauffeur)
    - https://pexels.com    (same searches)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
''')

# ─── main ─────────────────────────────────────────────────────────────────────

def main():
    print('\n  Prestige Limousine — Building website...\n')
    for d in ['css', 'js', 'assets']:
        os.makedirs(os.path.join(BASE, d), exist_ok=True)

    wf('index.html',    get_index())
    wf('services.html', get_services())
    wf('fleet.html',    get_fleet())
    wf('booking.html',  get_booking())
    wf('css/style.css', get_css())
    wf('js/script.js',  get_js())
    init_git()
    print_instructions()

if __name__ == '__main__':
    main()
