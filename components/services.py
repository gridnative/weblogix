from components.utils import asset_uri, render_html


def render() -> None:
    data_icon = asset_uri("assets", "icons", "icon-data-engineering.png")
    web_icon = asset_uri("assets", "icons", "icon-website-development.png")
    powerbi_icon = asset_uri("assets", "icons", "icon-powerbi-solutions.png")

    render_html(
        f"""
        <div id="services" class="section-title">Our Services</div>
        <section class="service-grid">
            <article class="service-card">
                <div class="service-head">
                    <img class="service-icon-img" src="{data_icon}" alt="">
                    <div>
                        <h3>Data Engineering</h3>
                        <p>Building reliable, scalable and cost-effective data pipelines and modern data platforms.</p>
                    </div>
                </div>
                <div class="check-list">
                    <div class="check">ETL/ELT Pipelines</div>
                    <div class="check">Data Warehouse Design</div>
                    <div class="check">Data Lake & Lakehouse</div>
                    <div class="check">Cloud Data Solutions</div>
                </div>
            </article>

            <article class="service-card">
                <div class="service-head">
                    <img class="service-icon-img" src="{web_icon}" alt="">
                    <div>
                        <h3>Website Development</h3>
                        <p>Crafting fast, responsive and modern websites that represent your brand and drive results.</p>
                    </div>
                </div>
                <div class="check-list">
                    <div class="check">Business Websites</div>
                    <div class="check">E-commerce Solutions</div>
                    <div class="check">Custom Web Applications</div>
                    <div class="check">Performance & SEO Optimization</div>
                </div>
            </article>

            <article class="service-card orange">
                <div class="service-head">
                    <img class="service-icon-img" src="{powerbi_icon}" alt="">
                    <div>
                        <h3>Power BI Solutions</h3>
                        <p>Empowering businesses with interactive dashboards, accurate reports and actionable insights.</p>
                    </div>
                </div>
                <div class="check-list">
                    <div class="check">Dashboard Development</div>
                    <div class="check">Data Modeling</div>
                    <div class="check">DAX & Calculations</div>
                    <div class="check">Report Automation</div>
                </div>
            </article>
        </section>
        """
    )
