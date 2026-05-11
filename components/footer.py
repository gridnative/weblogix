from components.navbar import logo_html
from components.utils import render_html


def render() -> None:
    render_html(
        f"""
        <section id="contact" class="footer-wrap">
            <div class="footer">
                <div>
                    {logo_html()}
                    <p>We enable data-driven organizations with Power BI, Data Engineering, Website Development and AI & technology training.</p>
                    <div class="socials">
                        <div class="social">in</div>
                        <div class="social">G</div>
                        <div class="social">YT</div>
                        <div class="social">X</div>
                    </div>
                </div>
                <div>
                    <h4>Quick Links</h4>
                    <div class="footer-links">
                        <a href="#">Home</a>
                        <a href="#services">Services</a>
                        <a href="#training">Courses</a>
                        <a href="#solutions">Solutions</a>
                        <a href="#resources">Resources</a>
                        <a href="#about">About Us</a>
                        <a href="#contact">Contact</a>
                    </div>
                </div>
                <div>
                    <h4>Services</h4>
                    <div class="footer-links">
                        <a href="#">Data Engineering</a>
                        <a href="#">Website Development</a>
                        <a href="#">Power BI Solutions</a>
                        <a href="#">Data Consulting</a>
                    </div>
                </div>
                <div>
                    <h4>Resources</h4>
                    <div class="footer-links">
                        <a href="#">Blog</a>
                        <a href="#">Case Studies</a>
                        <a href="#">Guides</a>
                        <a href="#">FAQ</a>
                        <a href="#">Documentation</a>
                    </div>
                </div>
                <div>
                    <h4>Subscribe to our newsletter</h4>
                    <p>Get the latest data insights, tips and course updates.</p>
                    <div class="subscribe"><input placeholder="Enter your email"><button>&rarr;</button></div>
                </div>
            </div>
            <div class="footer-bottom">
                <div>&copy; 2024 Weblogix. All rights reserved.</div>
                <div class="legal"><span>Privacy Policy</span><span>|</span><span>Terms & Conditions</span></div>
            </div>
        </section>
        """
    )
