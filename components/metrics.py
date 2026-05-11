from components.utils import asset_uri, render_html


def render() -> None:
    projects = asset_uri("assets", "icons", "metric-projects.png")
    trained = asset_uri("assets", "icons", "metric-trained.png")
    clients = asset_uri("assets", "icons", "metric-clients.png")
    rating = asset_uri("assets", "icons", "metric-rating.png")
    success = asset_uri("assets", "icons", "metric-success.png")

    render_html(
        f"""
        <section class="metrics">
            <div class="metric"><img class="metric-icon-img" src="{projects}" alt=""><div><h3>60+</h3><p>Projects Delivered</p></div></div>
            <div class="metric"><img class="metric-icon-img" src="{trained}" alt=""><div><h3>500+</h3><p>Professionals Trained</p></div></div>
            <div class="metric"><img class="metric-icon-img" src="{clients}" alt=""><div><h3>100+</h3><p>Satisfied Clients</p></div></div>
            <div class="metric"><img class="metric-icon-img" src="{rating}" alt=""><div><h3>4.9/5</h3><p>Average Rating</p></div></div>
            <div class="metric"><img class="metric-icon-img" src="{success}" alt=""><div><h3>99.9%</h3><p>Success Rate</p></div></div>
        </section>
        """
    )
