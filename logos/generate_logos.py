
import base64, os

LOGO_DIR = r"C:\Users\rprad\Documents\project\bills\logos"
os.makedirs(LOGO_DIR, exist_ok=True)

def svg_to_datauri(svg):
    b64 = base64.b64encode(svg.encode()).decode()
    return f"data:image/svg+xml;base64,{b64}"

# Each logo: professional inline SVG matching provider brand
logos = {}

logos["nv_energy"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="50" viewBox="0 0 220 50">
  <rect width="220" height="50" fill="none"/>
  <text x="5" y="35" font-family="Arial Black,Arial,sans-serif" font-size="28" font-weight="900" fill="#1a4d8f" letter-spacing="-1">NV</text>
  <text x="48" y="35" font-family="Arial,sans-serif" font-size="24" font-weight="700" fill="#1a4d8f">ENERGY</text>
  <rect x="5" y="42" width="210" height="3" fill="#f7941d"/>
</svg>'''

logos["spectrum"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="45" viewBox="0 0 200 45">
  <rect width="200" height="45" fill="none"/>
  <text x="5" y="33" font-family="Arial,sans-serif" font-size="26" font-weight="800" fill="#0066b3" letter-spacing="-0.5">SPECTRUM</text>
  <rect x="5" y="38" width="190" height="2.5" fill="#0066b3"/>
</svg>'''

logos["southwest_gas"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50" viewBox="0 0 200 50">
  <rect width="200" height="50" fill="none"/>
  <text x="5" y="22" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#d94e1f">SOUTHWEST</text>
  <text x="5" y="40" font-family="Arial Black,Arial,sans-serif" font-size="20" font-weight="900" fill="#d94e1f">GAS</text>
  <path d="M170 15 Q180 5 190 15 Q180 25 170 15 Z" fill="#d94e1f"/>
</svg>'''

logos["tmwa"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="50" viewBox="0 0 240 50">
  <rect width="240" height="50" fill="none"/>
  <circle cx="18" cy="25" r="14" fill="none" stroke="#0072b5" stroke-width="2.5"/>
  <path d="M18 15 C14 20 14 28 18 33 C22 28 22 20 18 15" fill="#0072b5"/>
  <text x="38" y="22" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#0072b5">TRUCKEE MEADOWS</text>
  <text x="38" y="37" font-family="Arial Black,Arial,sans-serif" font-size="14" font-weight="900" fill="#0072b5">WATER AUTHORITY</text>
</svg>'''

logos["att"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="50" viewBox="0 0 160 50">
  <rect width="160" height="50" fill="none"/>
  <circle cx="20" cy="25" r="16" fill="#009fdb"/>
  <circle cx="20" cy="25" r="10" fill="#fff"/>
  <circle cx="20" cy="25" r="4" fill="#009fdb"/>
  <text x="42" y="33" font-family="Arial Black,Arial,sans-serif" font-size="24" font-weight="900" fill="#009fdb" letter-spacing="-1">AT&amp;T</text>
</svg>'''

logos["waste_mgmt"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="50" viewBox="0 0 220 50">
  <rect width="220" height="50" fill="none"/>
  <text x="5" y="22" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#1a7a3a">WASTE</text>
  <text x="5" y="40" font-family="Arial Black,Arial,sans-serif" font-size="18" font-weight="900" fill="#1a7a3a">MANAGEMENT</text>
  <path d="M195 20 L205 20 L205 15 L210 25 L205 35 L205 30 L195 30 Z" fill="#1a7a3a"/>
</svg>'''

logos["dominion_energy"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="50" viewBox="0 0 240 50">
  <rect width="240" height="50" fill="none"/>
  <text x="5" y="22" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#0033a0">DOMINION</text>
  <text x="5" y="40" font-family="Arial Black,Arial,sans-serif" font-size="18" font-weight="900" fill="#e8431e">ENERGY</text>
  <rect x="5" y="43" width="120" height="3" fill="#e8431e"/>
</svg>'''

logos["entergy"] = '''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50" viewBox="0 0 200 50">
  <rect width="200" height="50" fill="none"/>
  <path d="M10 25 L20 10 L30 25 L20 40 Z" fill="#0033a0" opacity="0.8"/>
  <path d="M20 25 L30 10 L40 25 L30 40 Z" fill="#ffd700" opacity="0.8"/>
  <text x="48" y="35" font-family="Arial Black,Arial,sans-serif" font-size="24" font-weight="900" fill="#0033a0" letter-spacing="-0.5">ENTERGY</text>
</svg>'''

# Save as data URIs and also as standalone SVG files
for name, svg in logos.items():
    # Save SVG file
    svg_path = os.path.join(LOGO_DIR, f"{name}.svg")
    with open(svg_path, 'w') as f:
        f.write(svg)
    # Save data URI
    uri = svg_to_datauri(svg)
    uri_path = os.path.join(LOGO_DIR, f"{name}_uri.txt")
    with open(uri_path, 'w') as f:
        f.write(uri)
    print(f"  {name}: {os.path.getsize(svg_path)} bytes SVG -> data URI {len(uri)} chars")

print(f"\nTotal: {len(logos)} logos generated")
print(f"Dir: {LOGO_DIR}")
