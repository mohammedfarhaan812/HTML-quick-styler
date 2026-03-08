import gradio as gr
from datetime import datetime
from typing import Tuple, Dict, List
import html

# HTML QUICK-STYLER - CLEAN RUNNABLE VERSION
class ColorPaletteGenerator:
    """Generate visually cohesive color palettes"""
    
    @staticmethod
    def generate_palette(style: str = "modern") -> Dict[str, str]:
        """Generate a cohesive color palette based on style"""
        palettes = {
            'modern': {
                'primary': '#667eea',
                'secondary': '#764ba2',
                'accent': '#f093fb',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'vibrant': {
                'primary': '#ff6b6b',
                'secondary': '#ff8e72',
                'accent': '#f5576c',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'ocean': {
                'primary': '#0099cc',
                'secondary': '#006699',
                'accent': '#00ccff',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'forest': {
                'primary': '#27ae60',
                'secondary': '#1e8449',
                'accent': '#52be80',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'sunset': {
                'primary': '#ff8c42',
                'secondary': '#ff6b35',
                'accent': '#ffa751',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'luxury': {
                'primary': '#1a1a1a',
                'secondary': '#333333',
                'accent': '#FFD700',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'creative': {
                'primary': '#9b59b6',
                'secondary': '#8e44ad',
                'accent': '#e74c3c',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            },
            'minimal': {
                'primary': '#2c3e50',
                'secondary': '#34495e',
                'accent': '#3498db',
                'background': '#0f172a',
                'surface': '#1e293b',
                'text_primary': '#f1f5f9',
                'text_secondary': '#cbd5e1',
                'border': '#334155'
            }
        }
        return palettes.get(style.lower(), palettes['modern'])
    
    @staticmethod
    def get_light_palette(dark_palette: Dict[str, str]) -> Dict[str, str]:
        """Generate a light variant from a dark palette"""
        return {
            'primary': dark_palette['primary'],
            'secondary': dark_palette['secondary'],
            'accent': dark_palette['accent'],
            'background': '#f8fafc',
            'surface': '#ffffff',
            'text_primary': '#0f172a',
            'text_secondary': '#334155',
            'border': '#cbd5e1'
        }


class HTMLPageBuilder:
    """Build styled HTML pages from descriptions"""
    
    @staticmethod
    def extract_sections(description: str) -> List[str]:
        """Extract sections from description"""
        sections = []
        section_keywords = {
            'hero': ['hero', 'banner', 'landing', 'welcome'],
            'features': ['features', 'services', 'benefits', 'capabilities'],
            'about': ['about', 'team', 'company', 'story'],
            'portfolio': ['portfolio', 'gallery', 'work', 'projects', 'showcase'],
            'testimonials': ['testimonial', 'reviews', 'feedback', 'clients'],
            'pricing': ['pricing', 'plans', 'cost', 'packages'],
            'contact': ['contact', 'form', 'reach', 'get in touch'],
            'footer': ['footer', 'bottom', 'copyright']
        }
        
        desc_lower = description.lower()
        for section_type, keywords in section_keywords.items():
            for keyword in keywords:
                if keyword in desc_lower:
                    sections.append(section_type)
                    break
        
        if not sections:
            sections = ['hero', 'features', 'contact', 'footer']
        
        # Remove duplicates while preserving order
        unique_sections = []
        for section in sections:
            if section not in unique_sections:
                unique_sections.append(section)
        
        return unique_sections
    
    @staticmethod
    def generate_meta_tags(title: str, description: str) -> str:
        """Generate SEO meta tags"""
        safe_title = html.escape(title)
        safe_desc = html.escape(description[:160])
        return f'''    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{safe_title}</title>
    <meta name="description" content="{safe_desc}">
    <meta name="theme-color" content="#0f172a">
    <meta property="og:title" content="{safe_title}">
    <meta property="og:description" content="{safe_desc}">
    <meta property="og:type" content="website">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="author" content="HTML Quick-Styler">'''
    
    @staticmethod
    def generate_section_html(section_type: str, palette: Dict) -> str:
        """Generate HTML for specific section with an id attribute"""
        section_id = section_type
        sections = {
            'hero': f'''
    <section id="{section_id}" class="hero">
        <div class="hero-content">
            <h1>Welcome to Your Site</h1>
            <p>Create amazing web experiences with our platform</p>
            <button class="btn btn-primary">Get Started</button>
        </div>
    </section>''',
            
            'features': f'''
    <section id="{section_id}" class="features">
        <h2>Our Features</h2>
        <div class="features-grid">
            <div class="feature-card">
                <h3>Lightning Fast</h3>
                <p>Optimized performance for the best user experience</p>
            </div>
            <div class="feature-card">
                <h3>Secure by Default</h3>
                <p>Enterprise-grade security built into every page</p>
            </div>
            <div class="feature-card">
                <h3>Fully Responsive</h3>
                <p>Looks great on all devices and screen sizes</p>
            </div>
        </div>
    </section>''',
            
            'about': f'''
    <section id="{section_id}" class="about">
        <div class="about-content">
            <h2>About Us</h2>
            <p>We are dedicated to creating beautiful, functional websites that help businesses grow and succeed in the digital world.</p>
            <p>Our team combines creativity with technical expertise to deliver outstanding results.</p>
        </div>
    </section>''',
            
            'portfolio': f'''
    <section id="{section_id}" class="portfolio">
        <h2>Our Work</h2>
        <div class="portfolio-grid">
            <div class="portfolio-item">Project 1</div>
            <div class="portfolio-item">Project 2</div>
            <div class="portfolio-item">Project 3</div>
        </div>
    </section>''',
            
            'testimonials': f'''
    <section id="{section_id}" class="testimonials">
        <h2>What Our Clients Say</h2>
        <div class="testimonials-grid">
            <div class="testimonial">
                <p>"Excellent service and outstanding results!"</p>
                <span>- John Smith</span>
            </div>
            <div class="testimonial">
                <p>"Transformed our online presence completely."</p>
                <span>- Sarah Johnson</span>
            </div>
        </div>
    </section>''',
            
            'pricing': f'''
    <section id="{section_id}" class="pricing">
        <h2>Pricing Plans</h2>
        <div class="pricing-grid">
            <div class="pricing-card">
                <h3>Starter</h3>
                <p class="price">$29/mo</p>
                <ul>
                    <li>Basic Features</li>
                    <li>Email Support</li>
                    <li>1 User</li>
                </ul>
                <button class="btn btn-secondary">Choose Plan</button>
            </div>
            <div class="pricing-card featured">
                <h3>Professional</h3>
                <p class="price">$79/mo</p>
                <ul>
                    <li>All Starter Features</li>
                    <li>Priority Support</li>
                    <li>5 Users</li>
                    <li>Advanced Analytics</li>
                </ul>
                <button class="btn btn-primary">Choose Plan</button>
            </div>
            <div class="pricing-card">
                <h3>Enterprise</h3>
                <p class="price">$199/mo</p>
                <ul>
                    <li>All Professional Features</li>
                    <li>24/7 Phone Support</li>
                    <li>Unlimited Users</li>
                    <li>Custom Solutions</li>
                </ul>
                <button class="btn btn-secondary">Contact Us</button>
            </div>
        </div>
    </section>''',
            
            'contact': f'''
    <section id="{section_id}" class="contact">
        <h2>Contact Us</h2>
        <form class="contact-form">
            <input type="text" placeholder="Your Name" required>
            <input type="email" placeholder="Your Email" required>
            <textarea placeholder="Your Message" rows="5" required></textarea>
            <button type="submit" class="btn btn-primary">Send Message</button>
        </form>
    </section>''',
            
            'footer': f'''
    <footer id="{section_id}">
        <div class="footer-content">
            <p>&copy; 2024 Your Company. All rights reserved.</p>
            <div class="footer-links">
                <a href="#">Privacy</a>
                <a href="#">Terms</a>
                <a href="#">Contact</a>
            </div>
        </div>
    </footer>'''
        }
        
        return sections.get(section_type, '')
    
    @staticmethod
    def generate_nav_links(sections: List[str]) -> str:
        """Generate navigation links based on sections present"""
        display_names = {
            'hero': 'Home',
            'features': 'Features',
            'about': 'About',
            'portfolio': 'Work',
            'testimonials': 'Testimonials',
            'pricing': 'Pricing',
            'contact': 'Contact'
        }
        links = []
        for section in sections:
            if section in display_names:
                links.append(f'<a href="#{section}">{display_names[section]}</a>')
        return '\n                '.join(links)
    
    @staticmethod
    def generate_css(dark_palette: Dict, light_palette: Dict = None) -> str:
        """Generate comprehensive CSS with dark/light theme support"""
        if light_palette is None:
            light_palette = ColorPaletteGenerator.get_light_palette(dark_palette)
        
        return f'''    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        :root {{
            --primary: {dark_palette['primary']};
            --secondary: {dark_palette['secondary']};
            --accent: {dark_palette['accent']};
            --background: {dark_palette['background']};
            --surface: {dark_palette['surface']};
            --text-primary: {dark_palette['text_primary']};
            --text-secondary: {dark_palette['text_secondary']};
            --border: {dark_palette['border']};
        }}

        body.light-mode {{
            --primary: {light_palette['primary']};
            --secondary: {light_palette['secondary']};
            --accent: {light_palette['accent']};
            --background: {light_palette['background']};
            --surface: {light_palette['surface']};
            --text-primary: {light_palette['text_primary']};
            --text-secondary: {light_palette['text_secondary']};
            --border: {light_palette['border']};
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: var(--background);
            color: var(--text-primary);
            line-height: 1.6;
            min-height: 100vh;
            transition: background-color 0.3s, color 0.3s;
        }}

        .theme-toggle {{
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 50px;
            padding: 10px 15px;
            cursor: pointer;
            z-index: 1000;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            color: var(--text-primary);
            font-size: 1.2rem;
        }}

        header {{
            background: var(--surface);
            backdrop-filter: blur(10px);
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid var(--border);
        }}

        header nav {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            max-width: 1200px;
            margin: 0 auto;
        }}

        header h1 {{
            font-size: 1.5rem;
            color: var(--primary);
        }}

        header nav a {{
            color: var(--text-secondary);
            text-decoration: none;
            margin-left: 2rem;
            transition: color 0.3s;
        }}

        header nav a:hover {{
            color: var(--primary);
        }}

        main {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 2rem;
        }}

        section {{
            padding: 4rem 0;
        }}

        h1 {{ font-size: 2.5rem; }}
        h2 {{ font-size: 2rem; margin-bottom: 2rem; text-align: center; }}
        h3 {{ font-size: 1.3rem; }}

        .hero {{
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            padding: 6rem 0;
            text-align: center;
            border-radius: 20px;
            margin-top: 2rem;
        }}

        .hero h1 {{ color: white; font-size: 3rem; margin-bottom: 1rem; }}
        .hero p {{ font-size: 1.2rem; margin-bottom: 2rem; }}

        .btn {{
            padding: 0.8rem 2rem;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s;
            font-weight: 600;
        }}

        .btn-primary {{
            background: var(--primary);
            color: white;
        }}

        .btn-primary:hover {{
            background: var(--secondary);
            transform: translateY(-2px);
        }}

        .btn-secondary {{
            background: transparent;
            color: var(--primary);
            border: 2px solid var(--primary);
        }}

        .features-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
        }}

        .feature-card {{
            background: var(--surface);
            padding: 2rem;
            border-radius: 12px;
            border: 1px solid var(--border);
            transition: transform 0.3s;
        }}

        .feature-card:hover {{
            transform: translateY(-5px);
        }}

        .portfolio-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
        }}

        .portfolio-item {{
            background: var(--surface);
            padding: 3rem 1rem;
            text-align: center;
            border-radius: 12px;
            border: 1px solid var(--border);
        }}

        .testimonials-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
        }}

        .testimonial {{
            background: var(--surface);
            padding: 2rem;
            border-radius: 8px;
            border-left: 4px solid var(--primary);
        }}

        .testimonial p {{ font-style: italic; margin-bottom: 1rem; }}
        .testimonial span {{ color: var(--primary); font-weight: 600; }}

        .pricing-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 2rem;
        }}

        .pricing-card {{
            background: var(--surface);
            padding: 2rem;
            border-radius: 12px;
            border: 1px solid var(--border);
            text-align: center;
        }}

        .pricing-card.featured {{
            border: 2px solid var(--primary);
            transform: scale(1.05);
        }}

        .price {{
            font-size: 2rem;
            color: var(--primary);
            margin: 1rem 0;
        }}

        .pricing-card ul {{
            list-style: none;
            margin: 1.5rem 0;
            text-align: left;
        }}

        .pricing-card li {{
            padding: 0.5rem 0;
            color: var(--text-secondary);
        }}

        .pricing-card li::before {{
            content: "✓";
            color: var(--primary);
            margin-right: 0.5rem;
        }}

        .contact {{
            max-width: 600px;
            margin: 0 auto;
        }}

        .contact-form {{
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }}

        .contact-form input,
        .contact-form textarea {{
            padding: 1rem;
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
        }}

        footer {{
            background: var(--surface);
            padding: 3rem 0;
            margin-top: 4rem;
            border-top: 1px solid var(--border);
        }}

        .footer-content {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .footer-links a {{
            color: var(--text-secondary);
            text-decoration: none;
            margin-left: 2rem;
        }}

        @media (max-width: 768px) {{
            header nav {{
                flex-direction: column;
                gap: 1rem;
            }}
            header nav a {{
                margin: 0 1rem;
            }}
            .pricing-card.featured {{
                transform: scale(1);
            }}
            .footer-content {{
                flex-direction: column;
                gap: 1rem;
            }}
            .footer-links a {{
                margin: 0 1rem;
            }}
        }}
    </style>'''
    
    @staticmethod
    def generate_theme_toggle_script() -> str:
        """Generate JavaScript for the theme toggle button"""
        return '''
    <button class="theme-toggle" id="themeToggle" aria-label="Toggle dark/light mode">🌙</button>
    <script>
        const toggle = document.getElementById('themeToggle');
        const body = document.body;
        
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'light') {
            body.classList.add('light-mode');
            toggle.textContent = '☀️';
        }
        
        toggle.addEventListener('click', () => {
            body.classList.toggle('light-mode');
            toggle.textContent = body.classList.contains('light-mode') ? '☀️' : '🌙';
            localStorage.setItem('theme', body.classList.contains('light-mode') ? 'light' : 'dark');
        });
    </script>
        '''


class HTMLGenerationEngine:
    """Main engine for HTML page generation"""
    
    @staticmethod
    def generate_page(title: str, description: str, style: str = "modern", include_toggle: bool = True) -> Tuple[str, Dict]:
        """Generate complete HTML page"""
        dark_palette = ColorPaletteGenerator.generate_palette(style)
        light_palette = ColorPaletteGenerator.get_light_palette(dark_palette)
        
        sections = HTMLPageBuilder.extract_sections(description)
        meta_tags = HTMLPageBuilder.generate_meta_tags(title, description)
        sections_html = '\n\n'.join([
            HTMLPageBuilder.generate_section_html(section, dark_palette)
            for section in sections
        ])
        nav_links = HTMLPageBuilder.generate_nav_links(sections)
        css = HTMLPageBuilder.generate_css(dark_palette, light_palette)
        toggle_html = HTMLPageBuilder.generate_theme_toggle_script() if include_toggle else ''
        
        safe_title = html.escape(title)
        
        html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
{meta_tags}
{css}
</head>
<body>
    <header>
        <nav>
            <h1>{safe_title}</h1>
            <div>
                {nav_links}
            </div>
        </nav>
    </header>
    
    <main>
{sections_html}
    </main>
    
    {toggle_html}
</body>
</html>'''
        
        return html_content, dark_palette


# Global history
generation_history = []

def generate_html_page(title: str, description: str, style: str = "modern", include_toggle: bool = True) -> Tuple[str, str, str]:
    """Generate HTML page with styling"""
    if not title or not title.strip():
        return "", "❌ Please provide a page title!", ""
    if not description or not description.strip():
        return "", "❌ Please provide a page description!", ""
    
    try:
        html_output, palette = HTMLGenerationEngine.generate_page(title, description, style, include_toggle)
        
        color_info = f"""**🎨 Color Palette for '{style}' style:**

| Element | Color |
|---------|-------|
| Primary | {palette['primary']} |
| Secondary | {palette['secondary']} |
| Accent | {palette['accent']} |
| Background | {palette['background']} |
| Surface | {palette['surface']} |
| Text Primary | {palette['text_primary']} |
| Text Secondary | {palette['text_secondary']} |
| Border | {palette['border']} |"""
        
        generation_history.append({
            'title': title,
            'description': description,
            'html': html_output,
            'palette': palette,
            'timestamp': datetime.now().isoformat()
        })
        
        return html_output, "✅ HTML page generated successfully!", color_info
        
    except Exception as e:
        return "", f"❌ Error: {str(e)}", ""

def get_color_swatches(style: str) -> str:
    """Return HTML with color swatches for the selected style"""
    try:
        palette = ColorPaletteGenerator.generate_palette(style)
        html_output = '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(140px,1fr)); gap: 12px; margin-top: 20px;">'
        for name, color in palette.items():
            r = int(color[1:3], 16)
            g = int(color[3:5], 16)
            b = int(color[5:7], 16)
            text_color = '#ffffff' if (r * 0.299 + g * 0.587 + b * 0.114) < 128 else '#000000'
            
            html_output += f'''
            <div style="background:{color}; padding: 16px 8px; border-radius: 12px; text-align: center; color:{text_color}; font-weight: 500; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <div style="font-size: 0.9rem; text-transform: capitalize;">{name}</div>
                <div style="font-family: monospace; margin-top: 4px;">{color}</div>
            </div>'''
        html_output += '</div>'
        return html_output
    except Exception as e:
        return f"<p style='color: red;'>Error: {str(e)}</p>"

def preview_html(html_content: str) -> str:
    """Wrap HTML in an iframe for live preview"""
    if not html_content or not html_content.strip():
        return "<div style='text-align:center; padding:40px; background:#f5f5f5; border-radius:10px; color:#666;'>✨ Generate a page first to see preview</div>"
    try:
        escaped = html.escape(html_content)
        return f'<iframe srcdoc="{escaped}" style="width:100%; height:600px; border:1px solid #ddd; border-radius:12px;"></iframe>'
    except:
        return "<div style='color: red;'>Error generating preview</div>"

def load_saas_template():
    """Load SaaS template"""
    return "SaaS Platform", "hero banner with software product, features list with 3 items, pricing plans with three tiers, testimonials from customers, contact form, and footer", "modern"

def load_company_template():
    """Load company website template"""
    return "Company Name", "hero banner, about company, services offered, team members, contact information, and footer", "minimal"

def load_portfolio_template():
    """Load portfolio website template"""
    return "My Portfolio", "hero section with name, portfolio gallery of work, about me with skills, testimonials from clients, contact form, and footer", "creative"


# Create Gradio interface
with gr.Blocks(title="HTML Quick-Styler", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🎨 HTML Quick-Styler
    ### Generate professional HTML pages instantly
    
    Enter your page details below and get a fully styled, responsive HTML page with automatic section detection.
    """)
    
    html_state = gr.State()
    
    with gr.Tabs():
        # Tab 1: Generator
        with gr.TabItem("📄 Generate"):
            with gr.Row():
                with gr.Column(scale=1):
                    page_title = gr.Textbox(
                        label="Page Title",
                        value="My Awesome Website",
                        placeholder="Enter page title..."
                    )
                    
                    page_description = gr.Textbox(
                        label="Page Description",
                        value="hero banner, features list, about section, portfolio gallery, testimonials, pricing plans, contact form, and footer",
                        lines=3,
                        placeholder="Describe the sections you want..."
                    )
                    
                    color_style = gr.Dropdown(
                        ["modern", "vibrant", "ocean", "forest", "sunset", "luxury", "creative", "minimal"],
                        value="modern",
                        label="Color Style"
                    )
                    
                    include_toggle = gr.Checkbox(
                        label="Include dark/light mode toggle",
                        value=True
                    )
                    
                    generate_btn = gr.Button("🚀 Generate HTML", variant="primary")
                
                with gr.Column(scale=1):
                    html_output = gr.Code(
                        label="Generated HTML",
                        language="html",
                        lines=20
                    )
                    
                    status_msg = gr.Markdown("")
                    color_info = gr.Markdown("")
            
            def generate_and_update(title, desc, style, toggle):
                html, status, color = generate_html_page(title, desc, style, toggle)
                return html, status, color, html
            
            generate_btn.click(
                generate_and_update,
                inputs=[page_title, page_description, color_style, include_toggle],
                outputs=[html_output, status_msg, color_info, html_state]
            )
        
        # Tab 2: Preview
        with gr.TabItem("👁️ Preview"):
            gr.Markdown("### Live Preview")
            preview_component = gr.HTML(value=preview_html(""))
            
            def update_preview(html):
                return preview_html(html)
            
            html_state.change(
                update_preview,
                inputs=[html_state],
                outputs=[preview_component]
            )
        
        # Tab 3: Templates
        with gr.TabItem("📚 Templates"):
            gr.Markdown("### Quick Start Templates")
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("#### 🚀 SaaS Product")
                    saas_btn = gr.Button("Use SaaS Template")
                
                with gr.Column():
                    gr.Markdown("#### 🏢 Company")
                    company_btn = gr.Button("Use Company Template")
                
                with gr.Column():
                    gr.Markdown("#### 🎨 Portfolio")
                    portfolio_btn = gr.Button("Use Portfolio Template")
            
            saas_btn.click(
                load_saas_template,
                outputs=[page_title, page_description, color_style]
            )
            
            company_btn.click(
                load_company_template,
                outputs=[page_title, page_description, color_style]
            )
            
            portfolio_btn.click(
                load_portfolio_template,
                outputs=[page_title, page_description, color_style]
            )
        
        # Tab 4: Color Studio
        with gr.TabItem("🎨 Colors"):
            gr.Markdown("### Color Palette Explorer")
            
            with gr.Row():
                style_selector = gr.Radio(
                    ["modern", "vibrant", "ocean", "forest", "sunset", "luxury", "creative", "minimal"],
                    value="modern",
                    label="Choose Style",
                    container=False
                )
                
                show_btn = gr.Button("Show Colors", variant="primary")
            
            palette_display = gr.HTML()
            
            show_btn.click(
                get_color_swatches,
                inputs=[style_selector],
                outputs=[palette_display]
            )
        
        # Tab 5: Guide
        with gr.TabItem("📖 Guide"):
            gr.Markdown("""
            # 📖 User Guide
            
            ## How to Use
            
            ### 1. Enter Page Details
            - **Title**: Your page name
            - **Description**: Describe sections using keywords:
              - `hero`, `banner` → Hero section
              - `features`, `services` → Features grid
              - `about`, `team` → About section
              - `portfolio`, `gallery` → Portfolio
              - `testimonials`, `reviews` → Testimonials
              - `pricing`, `plans` → Pricing tables
              - `contact`, `form` → Contact form
              - `footer` → Footer
            
            ### 2. Choose Style
            - 8 professionally designed color schemes
            - Each with matching light/dark variants
            
            ### 3. Generate & Use
            - Copy the generated HTML
            - Preview live in the Preview tab
            - Deploy anywhere
            """)

# Launch the app
if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False
    )
