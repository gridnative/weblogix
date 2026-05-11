from components.utils import asset_uri, render_html


def render() -> None:
    tech_logos_uri = asset_uri("assets", "logos", "tech-logos.png")
    render_html(
        f"""
        <section class="trusted">
            <div class="trusted-title">Trusted by businesses and built on leading technologies</div>
            <img class="brand-strip" src="{tech_logos_uri}" alt="Azure, Google Cloud, AWS, Databricks, React, Angular, Node, Python, and Power BI logos">
        </section>
        """
    )
