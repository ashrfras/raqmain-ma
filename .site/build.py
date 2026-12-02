"""Render the static site with Python's standard library."""

import argparse
import json
from html import escape
from pathlib import Path
from string import Template
from textwrap import indent

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
PRODUCTS = json.loads((SOURCE / "products.json").read_text(encoding="utf-8"))
EMAIL = "contact@raqmain.ma"
HOME_TAGLINE = "صناعة التجارب الرقمية"
LOGO = '<img class="logo" src="/assets/raqmain-reference-logo.png" alt="رقمين" width="630" height="245">'
LEFT_ARROW = '<span aria-hidden="true">←</span>'


def template(filename, **values):
    rendered = Template((SOURCE / filename).read_text(encoding="utf-8")).substitute(values)
    return "\n".join(line for line in rendered.splitlines() if line.strip())


def link_html(label, url, classes):
    return f'<a class="{classes}" href="{escape(url)}">{label}</a>'


def button(label, url, secondary=False):
    classes = "button button-secondary" if secondary else "button"
    return link_html(label, url, classes)


def email_link(subject=""):
    url = f"mailto:{EMAIL}" + (f"?subject={subject}" if subject else "")
    return link_html(f"<bdi>{EMAIL}</bdi>", url, "text-link email-link")


def section_heading(title, heading_id, label="", description=""):
    parts = []
    if label:
        parts.append(f'<p class="eyebrow">{label}</p>')
    parts.append(f'<h2 id="{heading_id}">{title}</h2>')
    if description:
        parts.append(f'<p class="section-description">{description}</p>')
    return "\n".join(parts)


def card(body, modifier, *, section_id="", heading_id=""):
    tag = "section" if heading_id else "article"
    ident = f' id="{section_id}"' if section_id else ""
    heading = f' aria-labelledby="{heading_id}"' if heading_id else ""
    return f'<{tag} class="card {modifier}"{ident}{heading}>\n{indent(body, "  ")}\n</{tag}>'


def panel(title, heading_id, description, link, *, section_id=""):
    heading = section_heading(title, heading_id)
    body = f'{heading}\n<p>{description}</p>\n{link}'
    return card(body, "panel", section_id=section_id, heading_id=heading_id)


def graphic(symbol, classes, width, height, label=""):
    accessibility = f'role="img" aria-label="{escape(label)}"' if label else 'aria-hidden="true"'
    return (
        f'<svg class="{classes}" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" {accessibility}>\n'
        f'  <use href="/assets/illustrations.svg#{symbol}"></use>\n'
        '</svg>'
    )


def breadcrumbs(links, current):
    items = [f'<li><a href="{escape(url)}">{escape(label)}</a></li>' for label, url in links]
    items.append(f'<li><span aria-current="page">{escape(current)}</span></li>')
    return (
        '<nav class="breadcrumbs" aria-label="مسار التنقل">\n'
        '  <ol role="list">\n'
        + indent("\n".join(items), "    ")
        + '\n  </ol>\n</nav>'
    )


def page(content, title, description, path, favicon):
    home = path == "/"
    return template(
        "base.html",
        title=escape(title),
        description=escape(description),
        path=escape(path),
        favicon=favicon,
        extra_styles="" if home else '  <link rel="stylesheet" href="/assets/product-pages.css">',
        logo=LOGO,
        main_id="home" if home else "main",
        home_fragment="" if home else "/",
        back_to_top="home" if home else "top",
        contact_nav="" if home else '        <a href="/#contact">تواصل معنا</a>',
        content=indent(content, "    "),
    ) + "\n"


def home_card(slug, product):
    name = escape(product["name"])
    description = escape(product["home_description"])
    heading_id = f"{slug}-card-title"
    return (
        f'<a class="card product-card" href="/{slug}/" aria-labelledby="{heading_id}">\n'
        f'  <img class="card-icon" src="/assets/{slug}-web.webp" alt="" width="384" height="384" loading="lazy">\n'
        f'  <h3 id="{heading_id}">{name}</h3>\n'
        f'  <p>{description}</p>\n'
        '</a>'
    )


def home_page():
    return template(
        "home.html",
        tagline=HOME_TAGLINE,
        email_address=escape(EMAIL),
        discover=button(f"اكتشف منتجاتنا {LEFT_ARROW}", "#products"),
        hero_art=graphic(
            "studio-art", "hero-art", 540, 440,
            "رسم هندسي لحاسوب وهاتف وعناصر برمجية مترابطة",
        ).replace("\n", "\n  "),
        products_heading=indent(section_heading("أفكار تأخذ شكلاً رقمياً.", "products-title", "منتجاتنا"), "    "),
        products=indent("\n".join(home_card(slug, product) for slug, product in PRODUCTS.items()), "      "),
        about_heading=indent(section_heading("الهندسة والإبداع.<br>رؤية واحدة.", "about-title", "عن رقمين"), "    "),
    )


def product_page(slug, product):
    name = escape(product["name"])
    privacy_path = f"/{slug}/privacy"
    support = panel(
        "التواصل والدعم",
        "support-title",
        f"للمساعدة في استخدام {name}، أو الإبلاغ عن مشكلة، أو إرسال ملاحظاتك، راسل فريق رقمين. "
        "اذكر اسم التطبيق وإصدار النظام ووصف المشكلة لتسهيل مساعدتك.",
        email_link(f"{slug}%20support"),
        section_id="support",
    )
    privacy = panel(
        "سياسة الخصوصية",
        "privacy-title",
        f"تعرّف على البيانات التي يستخدمها {name}، وكيفية حفظها، والخيارات المتاحة لك.",
        link_html(f"قراءة سياسة خصوصية {name} {LEFT_ARROW}", privacy_path, "text-link"),
    )
    features = [
        card(f"<h3>{escape(title)}</h3>\n<p>{escape(description)}</p>", "feature-card")
        for title, description in product["features"]
    ]
    return template(
        "product.html",
        breadcrumbs=indent(breadcrumbs([("الرئيسية", "/")], product["name"]), "  "),
        slug=slug,
        name=name,
        subtitle=escape(product["subtitle"]),
        category=escape(product["category"]),
        languages=escape(product["languages"]),
        support_button=button("التواصل والدعم", "#support"),
        privacy_button=button("سياسة الخصوصية", privacy_path, secondary=True),
        overview_heading=indent(section_heading("عن التطبيق", "overview-title", description=escape(product["overview"])), "    "),
        features=indent("\n".join(features), "      "),
        support=indent(support, "  "),
        privacy=indent(privacy, "  "),
    )


def privacy_page(slug, product):
    name = product["name"]
    updated = product.get("policy_updated")
    policy = template(f"{slug}-policy.html", email_address=escape(EMAIL))
    contact = panel(
        "الدعم واستفسارات الخصوصية",
        "contact-title",
        f"لأي سؤال عن {escape(name)} أو سياسة الخصوصية، يمكنك التواصل مع الناشر Raqmain.",
        email_link(),
    )
    return template(
        "privacy.html",
        breadcrumbs=indent(breadcrumbs([("الرئيسية", "/"), (name, f"/{slug}/")], "سياسة الخصوصية"), "  "),
        title="سياسة الخصوصية",
        article_label=f"سياسة خصوصية {escape(name)}",
        updated=f'    <p class="policy-updated">{escape(updated)}</p>' if updated else "",
        policy=indent(policy, "    "),
        contact=indent(contact, "  "),
    )


def pages():
    yield "index.html", page(
        home_page(), f"رقمين | {HOME_TAGLINE}",
        "رقمين لصناعة التجارب الرقمية وتصميم تطبيقات للحياة اليومية.",
        "/", "raqmain-favicon.png",
    )
    for slug, product in PRODUCTS.items():
        name = product["name"]
        favicon = f"{slug}-favicon.png"
        yield f"{slug}/index.html", page(
            product_page(slug, product), f"{name} | رقمين",
            product["description"], f"/{slug}/", favicon,
        )
        yield f"{slug}/privacy.html", page(
            privacy_page(slug, product), f"سياسة خصوصية {name} | رقمين",
            f"سياسة خصوصية تطبيق {name} من رقمين، ومعلومات استخدام البيانات والتواصل.",
            f"/{slug}/privacy", favicon,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check whether the generated pages are current.")
    args = parser.parse_args()
    stale = []
    for filename, content in pages():
        destination = ROOT / filename
        if args.check:
            if not destination.exists() or destination.read_text(encoding="utf-8") != content:
                stale.append(filename)
        else:
            destination.write_text(content, encoding="utf-8")
    if stale:
        parser.exit(1, "Regenerate with python3 .site/build.py: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
