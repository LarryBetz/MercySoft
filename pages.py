"""Page content for both sites. Only facts Larry has confirmed belong here."""

# Paste the Zoho Form's public link (Share > Embed > iframe src) for each site.
ZOHO_FORM_COM = "https://forms.zohopublic.com/lbetz1/form/MercySoftcomContact/formperma/HysjV4qXRguoCLJGEaeeuBKpw8GlHWN2DKVdeI4W4KM"
ZOHO_FORM_ORG = "https://forms.zohopublic.com/lbetz1/form/MercySoftorgContact/formperma/6vNef8BOygC0tKX6ATFFUpSYpUMWBVTe6dWFDQuDVpk"
LINKEDIN_URL = ""  # optional; shown on About when set

ICON = {
    "process": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M9 6h4a2 2 0 0 1 2 2v7"/></svg>',
    "ai": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 9h6v6H9zM9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/></svg>',
    "training": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg>',
    "coach": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="7" r="4"/><path d="M2 21v-1a6 6 0 0 1 6-6h2a6 6 0 0 1 6 6v1"/><path d="M17 3.5a4 4 0 0 1 0 7M22 21v-1a6 6 0 0 0-4-5.6"/></svg>',
}


def cards(items):
    return "".join(
        f'<article class="card"><div class="icon">{ICON[i]}</div><h3>{t}</h3><p>{d}</p></article>'
        for i, t, d in items)


def contact_block(form_url, title):
    """Zoho Forms JavaScript embed: auto-resizing iframe (same behavior as Zoho's
    generated snippet, minus UTM tracking which needs Zoho's tracking script)."""
    if not form_url:
        return ('<div class="form-pending"><p><strong>Contact form coming soon.</strong> '
                'The Zoho form will appear here once it is published.</p></div>')
    perma = form_url.rstrip("/").rsplit("/", 1)[-1]
    return f"""<div id="zf_div_{perma}" class="form-embed"></div>
<noscript><iframe class="form-frame" src="{form_url}" title="{title}"></iframe></noscript>
<p class="form-fallback">Form not loading? <a href="{form_url}" target="_blank" rel="noopener">Open the contact form in a new tab</a>.</p>
<script>
(function () {{
  var perma = "{perma}", src = "{form_url}?zf_rszfm=1";
  try {{ src += "&referrername=" + encodeURIComponent(window.location.href.split("?")[0]); }} catch (e) {{}}
  var f = document.createElement("iframe");
  f.src = src; f.title = "{title}"; f.setAttribute("aria-label", "{title}");
  f.className = "form-frame";
  document.getElementById("zf_div_" + perma).appendChild(f);
  window.addEventListener("message", function (ev) {{
    if (ev.origin !== "https://forms.zohopublic.com" || typeof ev.data !== "string") return;
    var d = ev.data.split("|");
    if ((d.length === 2 || d.length === 3) && d[0] === perma) {{
      var h = (parseInt(d[1], 10) + 15) + "px";
      if (d.length === 3) {{ f.scrollIntoView(); setTimeout(function () {{ f.style.height = h; }}, 500); }}
      else {{ f.style.height = h; }}
    }}
  }}, false);
}})();
</script>"""


def about_body(audience_line):
    li = f'<p><a href="{LINKEDIN_URL}" rel="noopener">Connect on LinkedIn</a></p>' if LINKEDIN_URL else ""
    return f"""
<section><div class="wrap about">
 <picture class="portrait"><source srcset="/headshot.avif" type="image/avif"><source srcset="/headshot.webp" type="image/webp"><img src="/headshot.jpg" alt="Larry Betz" width="480" height="480" fetchpriority="high"></picture>
 <div>
  <h1>About Larry Betz</h1>
  <p>Larry Betz founded MercySoft to help organizations get more from their people, processes and technology. Over more than 25 years he has worked as a business consultant and leadership coach, led his own consulting firm, Gateway Solutions, and retired after a career at Microsoft.</p>
  <p>Today his focus is practical AI: helping leaders decide where it fits, deploying it safely alongside the systems they already rely on, and training teams to use it with confidence. {audience_line}</p>
  <ul class="facts">
   <li>25+ years of business consulting and process improvement</li>
   <li>Leadership coach to owners and executives</li>
   <li>Led his own consulting firm, Gateway Solutions</li>
   <li>Retired from Microsoft</li>
   <li>Hands-on AI deployment and training</li>
  </ul>
  {li}
 </div>
</div></section>"""


SERVICES_COM = [
    ("process", "Business process consulting",
     "Map how work really flows, remove manual steps and bottlenecks, and design processes that scale with your growth."),
    ("ai", "AI deployment",
     "Identify where AI pays off, choose the right tools, and roll them out securely alongside the systems you already run."),
    ("training", "AI training",
     "Hands-on training that gets your team using AI confidently and responsibly in their day-to-day work."),
    ("coach", "Leadership coaching",
     "Coaching for owners and leaders navigating growth, change and the shift to AI-enabled work."),
]

SERVICES_ORG = [
    ("process", "Process improvement",
     "Streamline intake, case management, volunteer coordination and reporting so more of your effort reaches the people you serve."),
    ("ai", "AI and cloud deployment",
     "Put affordable AI and cloud tools to work safely, with attention to the privacy of the people you serve."),
    ("training", "Staff and volunteer training",
     "Practical training that helps small teams and volunteers adopt new tools without disruption."),
    ("coach", "Leadership coaching",
     "Support for executive directors and boards leading change with limited time and budget."),
]

CASES = [
    ("Mortgage company", "Lead-to-loan process",
     "Analyzed a largely manual system and designed a single flow from lead management through sales and loan processing."),
    ("High-tech imaging hardware", "International sales process",
     "Designed an international lead-to-sales process with detailed executive reporting."),
    ("Financial services", "Process and IT security",
     "Optimized business processes and IT security to position the firm for rapid growth."),
    ("Water system manufacturer", "Sales operations",
     "Built sales processing, including quote tracking and order management, with real-time executive reporting available 24/7."),
]


def case_cards():
    # Each case has an empty .result slot for a measurable outcome (hidden while empty).
    return "".join(
        f'<article class="card case"><span class="tag">{c}</span><h3>{t}</h3><p>{d}</p><p class="result"></p></article>'
        for c, t, d in CASES)


TESTIMONIALS = """
<section class="testimonials alt"><div class="wrap">
 <h2>What clients say</h2>
 <div class="grid two">
  <!-- Add testimonials as: <blockquote><p>"Quote"</p><footer>Name, Title, Company</footer></blockquote> -->
 </div>
</div></section>"""

COM_HOME = f"""
<section class="hero"><div class="wrap">
 <p class="eyebrow">Business process &amp; AI consulting</p>
 <h1>Merging technology and process for growth</h1>
 <p class="lead">Manual processes limit growth. MercySoft helps growing businesses streamline how work gets done and put AI to work, guided by more than 25 years of consulting experience.</p>
 <div class="actions"><a class="btn ghost" href="/contact/">Start a conversation</a><a class="btn ghost" href="#services">See services</a></div>
</div></section>

<section id="services"><div class="wrap">
 <h2>How I help</h2>
 <p class="section-intro">You know your business. I bring an outside view from someone who has been in your shoes, to spot the pitfalls before they hit your bottom line.</p>
 <div class="grid four">{cards(SERVICES_COM)}</div>
</div></section>

<section class="alt"><div class="wrap">
 <h2>How we work together</h2>
 <p class="section-intro">A straightforward engagement, sized to your business.</p>
 <ol class="steps">
  <li><h3>Conversation</h3><p>We talk through your goals, pain points and where growth is stalling.</p></li>
  <li><h3>Assessment</h3><p>I review your current processes, systems and data to find what is slowing you down.</p></li>
  <li><h3>Plan</h3><p>You get a clear, prioritized plan: process changes, technology and AI opportunities.</p></li>
  <li><h3>Deliver and train</h3><p>We implement together and train your team so the improvements stick.</p></li>
 </ol>
</div></section>

<section id="work"><div class="wrap">
 <h2>Portfolio of work</h2>
 <p class="section-intro">Selected engagements across industries.</p>
 <div class="grid two">{case_cards()}</div>
</div></section>
{TESTIMONIALS}
<section class="cta"><div class="wrap">
 <h2>Ready to remove the friction from your growth?</h2>
 <p>Tell me a little about your business and I will follow up to set up a conversation.</p>
 <a class="btn ghost" href="/contact/">Contact MercySoft</a>
</div></section>"""

ORG_HOME = f"""
<section class="hero"><div class="wrap">
 <p class="eyebrow">Consulting for nonprofits</p>
 <h1>More of your effort reaching the people you serve</h1>
 <p class="lead">MercySoft offers the same business process, AI and leadership consulting used by commercial clients to nonprofit organizations, at a dramatically reduced cost.</p>
 <div class="actions"><a class="btn ghost" href="/contact/">Contact us</a><a class="btn ghost" href="#services">How we help</a></div>
</div></section>

<section id="services"><div class="wrap">
 <h2>How we help nonprofits</h2>
 <p class="section-intro">Small and mid-sized organizations serving people in need often run on manual processes and stretched staff. We help you work more efficiently so your mission goes further.</p>
 <div class="grid four">{cards(SERVICES_ORG)}</div>
</div></section>

<section class="alt"><div class="wrap">
 <h2>How it works</h2>
 <ol class="steps">
  <li><h3>Reach out</h3><p>Tell us about your organization and the challenge you are facing.</p></li>
  <li><h3>Conversation</h3><p>We talk through your mission, current processes and goals.</p></li>
  <li><h3>Plan</h3><p>You get a practical plan that fits your budget and capacity.</p></li>
  <li><h3>Deliver and train</h3><p>We help put it in place and train staff and volunteers.</p></li>
 </ol>
</div></section>

<section><div class="wrap">
 <h2>Nonprofit pricing</h2>
 <p class="section-intro">Nonprofit engagements are offered at a dramatically reduced cost compared with commercial consulting. Contact us to discuss your organization and what would help most.</p>
 <a class="btn" href="/contact/">Contact us</a>
</div></section>
{TESTIMONIALS}
<section class="cta"><div class="wrap">
 <h2>Let us help your mission go further</h2>
 <p>Share a little about your organization and we will follow up.</p>
 <a class="btn ghost" href="/contact/">Contact us</a>
</div></section>"""

NOT_FOUND = """
<section><div class="wrap"><h1>Page not found</h1><p>That page has moved or no longer exists.</p><p><a class="btn" href="/">Go to the home page</a></p></div></section>"""


EFFECTIVE = "December 22, 2026"


def privacy_body(site_name, form_fields):
    return f"""
<section><div class="wrap prose">
 <h1>Privacy Policy</h1>
 <p>Effective {EFFECTIVE}. This policy explains what {site_name} (operated by MercySoft, LLC) collects through this website, why, and the choices you have.</p>

 <h2>What we collect</h2>
 <ul>
  <li><strong>Contact form.</strong> When you send the form we receive {form_fields}, and your message. You choose what to send.</li>
  <li><strong>Basic visit statistics.</strong> We use Cloudflare Web Analytics to count page views. It does not use cookies, does not build a profile of you, and does not track you across other sites.</li>
  <li><strong>Server and security logs.</strong> Our host, Cloudflare, processes technical data such as your IP address and browser type to deliver the site and protect it from attacks.</li>
 </ul>
 <p>We do not ask for payment details, government ID numbers or health information, and we do not knowingly collect information from children under 13.</p>

 <h2>How we use it</h2>
 <p>We use what you send through the form only to reply to your inquiry and, if we work together, to manage that engagement. We do not sell or rent your information, we do not share it for advertising, and we do not add you to a mailing list.</p>

 <h2>Who processes it for us</h2>
 <ul>
  <li><a href="https://www.zoho.com/privacy.html">Zoho</a> hosts the contact form, its spam check and the email we use to reply.</li>
  <li><a href="https://www.cloudflare.com/privacypolicy/">Cloudflare</a> hosts this website and provides the visit statistics.</li>
 </ul>
 <p>These providers handle data on our behalf under their own privacy and security terms. We may also disclose information if the law requires it.</p>

 <h2 id="cookies">Cookies</h2>
 <p>This website does not set cookies of its own and uses no advertising or tracking cookies. The contact form, provided by Zoho, sets a technical cookie that routes your submission to the right server and helps block spam. That cookie is needed for the form to work, so there is no cookie banner.</p>

 <h2>How long we keep it</h2>
 <p>We keep form messages for as long as needed to respond and for our normal business records, then delete them.</p>

 <h2>Your choices</h2>
 <p>You can ask to see, correct or delete the information you sent us. Use the <a href="/contact/">contact form</a> and say what you would like us to do. We will respond within 30 days.</p>

 <h2>Changes</h2>
 <p>If this policy changes, we will post the new version here with a new effective date.</p>
</div></section>"""


def terms_body(site_name):
    return f"""
<section><div class="wrap prose">
 <h1>Terms of Use</h1>
 <p>Effective {EFFECTIVE}. These terms apply to your use of this website, operated by MercySoft, LLC as {site_name}. By using the site you agree to them.</p>

 <h2>Information only</h2>
 <p>The content on this site is general information about our services. It is not professional, legal or financial advice for your situation. Consulting work is provided only under a separate written agreement.</p>

 <h2>Our content</h2>
 <p>The text, logos and images on this site belong to MercySoft, LLC. You may share links to the site, but please do not copy or reuse its content without permission.</p>

 <h2>Links to other sites</h2>
 <p>We link to other websites for convenience. We are not responsible for their content or privacy practices.</p>

 <h2>No warranty</h2>
 <p>We work to keep the site accurate and available, but it is provided "as is", without warranties of any kind.</p>

 <h2>Limitation of liability</h2>
 <p>To the extent the law allows, MercySoft, LLC is not liable for any loss arising from your use of this website.</p>

 <h2>Governing law</h2>
 <p>These terms are governed by the laws of the State of Washington, United States, without regard to its conflict-of-law rules.</p>

 <h2>Privacy</h2>
 <p>Our <a href="/privacy/">Privacy Policy</a> explains how we handle information you send us.</p>

 <h2>Changes and questions</h2>
 <p>We may update these terms and will post changes here with a new effective date. Questions are welcome through our <a href="/contact/">contact form</a>.</p>
</div></section>"""


FORM_NOTICE = ('<p class="form-notice">We use what you send only to reply to your inquiry. We never sell it or add you to a mailing list. '
               'See our <a href="/privacy/">Privacy Policy</a>.</p>')

ORG_ID = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "MercySoft Non-Profit Consulting",
          "url": "https://mercysoft.org", "logo": "https://mercysoft.org/logo.png",
          "parentOrganization": {"@type": "Organization", "name": "MercySoft, LLC", "url": "https://mercysoft.com"},
          "founder": {"@type": "Person", "name": "Larry Betz"},
          "description": "Business process, AI and leadership consulting for nonprofit organizations at a reduced cost."}
COM_ID = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "MercySoft, LLC",
          "url": "https://mercysoft.com", "logo": "https://mercysoft.com/logo.png",
          "founder": {"@type": "Person", "name": "Larry Betz"},
          "description": "Business process consulting, AI deployment and training, and leadership coaching for growing businesses."}

SITES = {
    "com": {
        "name": "MercySoft", "domain": "mercysoft.com", "url": "https://mercysoft.com",
        "logo_alt": "MercySoft Business Consulting",
        "nav": [("Services", "/#services"), ("Work", "/#work"), ("About", "/about/")],
        "footer_blurb": "Business process consulting, AI deployment and training, and leadership coaching for growing businesses.",
        "sister_label": "Nonprofits", "sister_url": "https://mercysoft.org", "sister_text": "Reduced-cost consulting for nonprofits",
        "jsonld": COM_ID, "logo_size": (440, 90), "redirects": {"/contactus": "/contact/"},
        "pages": [
            {"path": "/", "title": "MercySoft | Business Process & AI Consulting",
             "description": "Business process consulting, AI deployment and training, and leadership coaching for growing businesses, backed by 25+ years of experience.",
             "body": COM_HOME},
            {"path": "/about/", "title": "About Larry Betz | MercySoft",
             "description": "Larry Betz brings 25+ years of business consulting, leadership coaching and AI deployment, including Gateway Solutions and Microsoft.",
             "body": about_body("MercySoft also serves nonprofits at a reduced cost through <a href=\"https://mercysoft.org\">mercysoft.org</a>.")},
            {"path": "/contact/", "title": "Contact | MercySoft",
             "description": "Contact MercySoft about business process consulting, AI deployment and training, or leadership coaching.",
             "body": f'<section><div class="wrap"><h1>Contact MercySoft</h1><p class="section-intro">Tell me about your business and what you would like to improve. I will follow up to set up a conversation.</p>{FORM_NOTICE}{contact_block(ZOHO_FORM_COM, "MercySoft contact form")}</div></section>'},
            {"path": "/privacy/", "title": "Privacy Policy | MercySoft", "description": "How MercySoft handles information sent through this website.",
             "body": privacy_body("MercySoft", "your name, company, phone number, email address")},
            {"path": "/terms/", "title": "Terms of Use | MercySoft", "description": "Terms of use for the MercySoft website.", "body": terms_body("MercySoft")},
            {"path": "/404", "title": "Page not found | MercySoft", "description": "Page not found.", "body": NOT_FOUND},
        ],
    },
    "org": {
        "name": "MercySoft Non-Profit Consulting", "domain": "mercysoft.org", "url": "https://mercysoft.org",
        "logo_alt": "MercySoft Non-Profit Consulting",
        "nav": [("How we help", "/#services"), ("About", "/about/")],
        "footer_blurb": "Business process, AI and leadership consulting for nonprofit organizations, at a dramatically reduced cost.",
        "sister_label": "Businesses", "sister_url": "https://mercysoft.com", "sister_text": "MercySoft Business Consulting",
        "jsonld": ORG_ID, "logo_size": (440, 88), "redirects": {"/mission": "/about/"},
        "pages": [
            {"path": "/", "title": "MercySoft | Consulting for Nonprofits",
             "description": "Business process, AI and leadership consulting for nonprofit organizations at a dramatically reduced cost.",
             "body": ORG_HOME},
            {"path": "/about/", "title": "About | MercySoft Non-Profit Consulting",
             "description": "Larry Betz brings 25+ years of business consulting, leadership coaching and AI deployment to nonprofits at a reduced cost.",
             "body": about_body("Through mercysoft.org he offers that same experience to nonprofit organizations at a dramatically reduced cost.")},
            {"path": "/contact/", "title": "Contact | MercySoft Non-Profit Consulting",
             "description": "Contact MercySoft about reduced-cost consulting for your nonprofit organization.",
             "body": f'<section><div class="wrap"><h1>Contact us</h1><p class="section-intro">Tell us about your organization, who you serve and what you would like to improve. We will follow up.</p>{FORM_NOTICE}{contact_block(ZOHO_FORM_ORG, "MercySoft nonprofit contact form")}</div></section>'},
            {"path": "/privacy/", "title": "Privacy Policy | MercySoft", "description": "How MercySoft handles information sent through this website.",
             "body": privacy_body("MercySoft Non-Profit Consulting", "your name, organization, phone number, email address, organization type")},
            {"path": "/terms/", "title": "Terms of Use | MercySoft", "description": "Terms of use for the MercySoft website.", "body": terms_body("MercySoft Non-Profit Consulting")},
            {"path": "/404", "title": "Page not found | MercySoft", "description": "Page not found.", "body": NOT_FOUND},
        ],
    },
}
