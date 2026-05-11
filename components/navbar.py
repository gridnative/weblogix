from components.utils import asset_uri, render_html


def logo_html() -> str:
    logo_uri = asset_uri("assets", "logos", "weblogix-logo.png")
    return f'<div class="logo"><img class="logo-img" src="{logo_uri}" alt="Weblogix"></div>'


def render() -> None:
    render_html(
        f"""
        <nav class="topbar">
            {logo_html()}
            <div class="nav">
                <a class="active" href="#">Home</a>
                <a href="#services">Services</a>
                <a href="#training">Courses</a>
                <a href="#solutions">Solutions</a>
                <a href="#resources">Resources</a>
                <a href="#about">About Us</a>
                <a href="#contact">Contact</a>
            </div>
            <a class="nav-cta" href="#contact">Get in Touch <span>&rarr;</span></a>
        </nav>
        """
    )
