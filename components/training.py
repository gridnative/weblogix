from components.utils import asset_uri, render_html


def render() -> None:
    training_icon = asset_uri("assets", "icons", "icon-corporate-training.png")
    illustration = asset_uri("assets", "images", "training-illustration.png")

    render_html(
        f"""
        <div id="training" class="section-title">AI and Tech Training</div>
        <section class="training">
            <div>
                <div class="training-main">
                    <div class="people-icon">
                        <img class="training-icon-img" src="{training_icon}" alt="">
                    </div>
                    <div>
                        <h3>Corporate Training</h3>
                        <p>Customized training programs for teams to upskill, reskill and drive business transformation.</p>
                    </div>
                    <div class="training-points">
                        <div class="check">Customized Curriculum</div>
                        <div class="check">On-site & Online Training</div>
                        <div class="check">Hands-on Workshops</div>
                        <div class="check">Performance Tracking & Reports</div>
                    </div>
                </div>
                <a class="training-cta" href="#contact">Request Training <span>&rarr;</span></a>
            </div>
            <div class="classroom" aria-label="Training classroom illustration">
                <img class="training-illustration-img" src="{illustration}" alt="Instructor presenting charts to a training group">
            </div>
        </section>
        """
    )
