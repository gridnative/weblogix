from components.utils import asset_uri, render_html


def render() -> None:
    hero_uri = asset_uri("assets", "images", "data-platform-hero.png")
    render_html(
        f"""
        <section class="hero">
            <div>
                <div class="eyebrow">Data &bull; Insights &bull; Intelligence</div>
                <h1>Transforming Data Into <span class="grad">Intelligent Decisions</span></h1>
                <p class="hero-copy">
                    We build modern data solutions, scalable data platforms, future-ready websites,
                    and insight-driven dashboards for businesses.
                </p>
            </div>
            <div class="diagram" aria-label="Data platform architecture illustration">
                <img class="hero-graphic" src="{hero_uri}" alt="Data engineering, warehouse, dashboard, web application, and code editor workflow">
            </div>
        </section>
        """
    )
