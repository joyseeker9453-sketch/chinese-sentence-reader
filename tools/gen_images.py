"""Placeholder vector illustrations: one SVG per sentence, composed from a small icon set."""
import json, os, random

D = json.load(open('data.json', encoding='utf-8'))
OUT = '../site/images'
os.makedirs(OUT, exist_ok=True)

K = '#1b1a19'  # outline ink
def g(body): return body  # icons are drawn in a 100x100 box

ICONS = {
 'laptop': g(f'<rect x="22" y="26" width="56" height="38" rx="4" fill="#9cc3e6" stroke="{K}" stroke-width="3"/><path d="M12 72h76l-6 8H18z" fill="#d8d2c8" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M32 38h24M32 48h36" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'),
 'printer': g(f'<rect x="30" y="14" width="40" height="22" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="14" y="34" width="72" height="34" rx="6" fill="#b9b4ad" stroke="{K}" stroke-width="3"/><rect x="30" y="56" width="40" height="30" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M38 66h24M38 74h18" stroke="{K}" stroke-width="3"/>'),
 'fish': g(f'<path d="M14 50c14-20 44-24 62 0-18 24-48 20-62 0z" fill="#5bb4f0" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M76 50l14-14v28z" fill="#5bb4f0" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="30" cy="46" r="4" fill="{K}"/>'),
 'fruit': g(f'<circle cx="50" cy="56" r="28" fill="#e53935" stroke="{K}" stroke-width="3"/><path d="M50 30c0-8 4-14 10-16" stroke="{K}" stroke-width="3" fill="none"/><path d="M52 24c8-8 20-6 22 0-8 6-16 6-22 0z" fill="#7bc67e" stroke="{K}" stroke-width="3"/>'),
 'cookie': g(f'<circle cx="50" cy="50" r="32" fill="#d9a066" stroke="{K}" stroke-width="3"/><circle cx="38" cy="40" r="5" fill="#5a3a22"/><circle cx="60" cy="36" r="4" fill="#5a3a22"/><circle cx="58" cy="60" r="5" fill="#5a3a22"/><circle cx="38" cy="62" r="4" fill="#5a3a22"/>'),
 'veg': g(f'<path d="M50 88L30 38h40z" fill="#f28c28" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M50 38c-6-12-14-18-22-18M50 38c0-12 0-20 0-26M50 38c6-12 14-18 22-18" stroke="#4caf7d" stroke-width="5" fill="none" stroke-linecap="round"/>'),
 'star': g(f'<path d="M50 12l11 24 26 3-19 18 5 26-23-13-23 13 5-26-19-18 26-3z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
 'mountain': g(f'<path d="M6 84l30-48 16 22 12-16 30 42z" fill="#8fb98a" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M36 36l8 13-8-4-8 4z" fill="#fff" stroke="{K}" stroke-width="2"/><path d="M64 42V14l16 7-16 7" fill="#e4572e" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
 'book': g(f'<path d="M50 28c-10-8-24-10-38-8v56c14-2 28 0 38 8 10-8 24-10 38-8V20c-14-2-28 0-38 8z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M50 28v56" stroke="{K}" stroke-width="3"/><path d="M22 36h18M22 46h18M60 36h18M60 46h18" stroke="#5b8def" stroke-width="3"/>'),
 'bill': g(f'<rect x="10" y="28" width="80" height="44" rx="6" fill="#7bc67e" stroke="{K}" stroke-width="3"/><circle cx="50" cy="50" r="12" fill="#bfe6c0" stroke="{K}" stroke-width="3"/><text x="50" y="56" font-size="16" text-anchor="middle" font-family="Arial" font-weight="700" fill="{K}">$</text>'),
 'coin': g(f'<circle cx="50" cy="50" r="30" fill="#f5c542" stroke="{K}" stroke-width="3"/><circle cx="50" cy="50" r="21" fill="none" stroke="{K}" stroke-width="2"/><text x="50" y="58" font-size="22" text-anchor="middle" font-family="Arial" font-weight="700" fill="{K}">$</text>'),
 'wallet': g(f'<rect x="14" y="30" width="72" height="48" rx="8" fill="#b9775a" stroke="{K}" stroke-width="3"/><rect x="58" y="44" width="28" height="18" rx="5" fill="#d99a7c" stroke="{K}" stroke-width="3"/><circle cx="68" cy="53" r="3" fill="{K}"/><path d="M22 30l40-12 6 12" fill="#7bc67e" stroke="{K}" stroke-width="3"/>'),
 'atm': g(f'<rect x="22" y="12" width="56" height="78" rx="6" fill="#9fb8d6" stroke="{K}" stroke-width="3"/><rect x="30" y="20" width="40" height="24" rx="3" fill="#e8f2ff" stroke="{K}" stroke-width="3"/><rect x="30" y="52" width="10" height="8" fill="#fff" stroke="{K}" stroke-width="2"/><rect x="45" y="52" width="10" height="8" fill="#fff" stroke="{K}" stroke-width="2"/><rect x="60" y="52" width="10" height="8" fill="#fff" stroke="{K}" stroke-width="2"/><rect x="34" y="70" width="32" height="5" fill="{K}"/>'),
 'card': g(f'<rect x="12" y="26" width="76" height="48" rx="7" fill="#5b8def" stroke="{K}" stroke-width="3"/><rect x="12" y="36" width="76" height="9" fill="{K}"/><rect x="20" y="54" width="16" height="11" rx="2" fill="#f5c542" stroke="{K}" stroke-width="2"/>'),
 'bank': g(f'<path d="M12 36L50 14l38 22z" fill="#e5e0d5" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="18" y="38" width="64" height="6" fill="#e5e0d5" stroke="{K}" stroke-width="3"/><rect x="24" y="46" width="8" height="30" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="46" y="46" width="8" height="30" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="68" y="46" width="8" height="30" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="14" y="78" width="72" height="8" fill="#e5e0d5" stroke="{K}" stroke-width="3"/>'),
 'phone': g(f'<rect x="32" y="10" width="36" height="80" rx="8" fill="#3b3b3b" stroke="{K}" stroke-width="3"/><rect x="36" y="18" width="28" height="60" rx="3" fill="#8fd3ff"/><circle cx="50" cy="84" r="3" fill="#ddd"/>'),
 'passport': g(f'<rect x="24" y="12" width="52" height="76" rx="5" fill="#264f8c" stroke="{K}" stroke-width="3"/><circle cx="50" cy="44" r="13" fill="none" stroke="#f5c542" stroke-width="3"/><path d="M37 44h26M50 31v26" stroke="#f5c542" stroke-width="2"/><rect x="36" y="66" width="28" height="4" fill="#f5c542"/>'),
 'doc': g(f'<path d="M24 10h38l14 14v66H24z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M62 10v14h14" fill="none" stroke="{K}" stroke-width="3"/><path d="M33 40h34M33 52h34M33 64h24" stroke="#9aa" stroke-width="4" stroke-linecap="round"/>'),
 'pen': g(f'<path d="M24 76l6-18 40-40 12 12-40 40z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M24 76l6-18 12 12z" fill="#f3d9b1" stroke="{K}" stroke-width="3"/><path d="M14 88c14-6 24 4 38-2" stroke="#2d6cdf" stroke-width="3" fill="none"/>'),
 'swap': g(f'<path d="M16 38h58l-12-12M84 62H26l12 12" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="22" cy="62" r="0"/>'),
 'chart': g(f'<rect x="12" y="14" width="76" height="72" rx="6" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M20 70l16-14 12 8 14-22 18 10" fill="none" stroke="#e4572e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'),
 'piggy': g(f'<ellipse cx="50" cy="56" rx="32" ry="24" fill="#f6a6c1" stroke="{K}" stroke-width="3"/><circle cx="78" cy="54" r="8" fill="#f6a6c1" stroke="{K}" stroke-width="3"/><path d="M34 34l6 10M58 34l-4 10" stroke="{K}" stroke-width="3"/><rect x="42" y="30" width="16" height="4" fill="{K}"/><circle cx="62" cy="50" r="3" fill="{K}"/><path d="M32 78v8M62 78v8" stroke="{K}" stroke-width="5"/>'),
 'plane': g(f'<path d="M10 54l80-24-10 12-50 18 8 20-10 2-12-20-12 4z" fill="#dfe8f5" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
 'house': g(f'<path d="M14 48L50 16l36 32" fill="#e4572e" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="22" y="46" width="56" height="40" fill="#fff3d6" stroke="{K}" stroke-width="3"/><rect x="42" y="60" width="16" height="26" fill="#b9775a" stroke="{K}" stroke-width="3"/>'),
 'bed': g(f'<rect x="10" y="50" width="80" height="20" rx="4" fill="#9fb8d6" stroke="{K}" stroke-width="3"/><rect x="14" y="40" width="22" height="12" rx="5" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M10 34v48M90 56v26" stroke="{K}" stroke-width="5"/><text x="64" y="38" font-size="18" font-family="Arial" font-weight="700" fill="{K}">z z</text>'),
 'ac': g(f'<rect x="12" y="24" width="76" height="30" rx="6" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M20 46h60" stroke="{K}" stroke-width="3"/><path d="M30 62l-4 14M50 62v16M70 62l4 14" stroke="#5bb4f0" stroke-width="4" stroke-linecap="round"/>'),
 'truck': g(f'<rect x="10" y="34" width="50" height="34" fill="#f5c542" stroke="{K}" stroke-width="3"/><path d="M60 44h16l12 12v12H60z" fill="#ffe08a" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="26" cy="72" r="8" fill="#555" stroke="{K}" stroke-width="3"/><circle cx="72" cy="72" r="8" fill="#555" stroke="{K}" stroke-width="3"/><path d="M22 22c4-6 8 6 12 0M40 18c4-6 8 6 12 0" stroke="{K}" stroke-width="3" fill="none"/>'),
 'roach': g(f'<ellipse cx="50" cy="56" rx="16" ry="26" fill="#7a4a2a" stroke="{K}" stroke-width="3"/><circle cx="50" cy="28" r="8" fill="#5a3418" stroke="{K}" stroke-width="3"/><path d="M44 22c-8-12-16-14-22-12M56 22c8-12 16-14 22-12M34 46H18M34 58H14M36 70H20M66 46h16M66 58h20M64 70h16" stroke="{K}" stroke-width="3" fill="none"/>'),
 'cat': g(f'<path d="M26 40l4-22 14 14h12l14-14 4 22v18c0 16-12 26-24 26S26 74 26 58z" fill="#f2a65a" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="40" cy="52" r="3" fill="{K}"/><circle cx="60" cy="52" r="3" fill="{K}"/><path d="M46 62l4 3 4-3M30 62h-14M70 62h14" stroke="{K}" stroke-width="2" fill="none"/>'),
 'dog': g(f'<ellipse cx="50" cy="54" rx="24" ry="26" fill="#d8b38a" stroke="{K}" stroke-width="3"/><ellipse cx="26" cy="46" rx="8" ry="18" fill="#8a5a3a" stroke="{K}" stroke-width="3"/><ellipse cx="74" cy="46" rx="8" ry="18" fill="#8a5a3a" stroke="{K}" stroke-width="3"/><circle cx="42" cy="50" r="3" fill="{K}"/><circle cx="58" cy="50" r="3" fill="{K}"/><ellipse cx="50" cy="62" rx="6" ry="4" fill="{K}"/><path d="M50 66v6" stroke="{K}" stroke-width="2"/>'),
 'shirt': g(f'<path d="M32 16l-20 12 8 16 8-4v44h44V40l8 4 8-16-20-12c-2 8-8 12-18 12S34 24 32 16z" fill="#6fa8dc" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
 'sun': g(f'<circle cx="50" cy="50" r="18" fill="#f5c542" stroke="{K}" stroke-width="3"/><path d="M50 14v12M50 74v12M14 50h12M74 50h12M24 24l8 8M68 68l8 8M76 24l-8 8M32 68l-8 8" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'),
 'bus': g(f'<rect x="14" y="18" width="72" height="56" rx="10" fill="#4caf7d" stroke="{K}" stroke-width="3"/><rect x="22" y="26" width="56" height="22" rx="3" fill="#dff5ff" stroke="{K}" stroke-width="3"/><circle cx="30" cy="78" r="7" fill="#555" stroke="{K}" stroke-width="3"/><circle cx="70" cy="78" r="7" fill="#555" stroke="{K}" stroke-width="3"/><circle cx="26" cy="60" r="4" fill="#fff59d"/><circle cx="74" cy="60" r="4" fill="#fff59d"/>'),
 'train': g(f'<rect x="22" y="10" width="56" height="66" rx="14" fill="#e4572e" stroke="{K}" stroke-width="3"/><rect x="30" y="20" width="40" height="22" rx="4" fill="#dff5ff" stroke="{K}" stroke-width="3"/><circle cx="36" cy="58" r="4" fill="#fff59d"/><circle cx="64" cy="58" r="4" fill="#fff59d"/><path d="M34 76l-8 14M66 76l8 14" stroke="{K}" stroke-width="4"/>'),
 'scooter': g(f'<circle cx="24" cy="72" r="11" fill="#555" stroke="{K}" stroke-width="3"/><circle cx="76" cy="72" r="11" fill="#555" stroke="{K}" stroke-width="3"/><path d="M24 72h40l12-34h-10" fill="none" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M30 60h30l-6-14H34z" fill="#e4572e" stroke="{K}" stroke-width="3"/>'),
 'helmet': g(f'<path d="M14 66c0-26 16-44 38-44s34 18 34 44z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M10 66h82" stroke="{K}" stroke-width="5" stroke-linecap="round"/><path d="M50 22v44" stroke="{K}" stroke-width="3"/>'),
 'pin': g(f'<path d="M50 90S22 58 22 38a28 28 0 0 1 56 0c0 20-28 52-28 52z" fill="#e4572e" stroke="{K}" stroke-width="3"/><circle cx="50" cy="38" r="10" fill="#fff" stroke="{K}" stroke-width="3"/>'),
 'rain': g(f'<path d="M26 56a14 14 0 0 1 4-27 20 20 0 0 1 38 4 12 12 0 0 1 4 23z" fill="#cfd8e3" stroke="{K}" stroke-width="3"/><path d="M34 66l-4 12M50 66l-4 12M66 66l-4 12" stroke="#2d6cdf" stroke-width="4" stroke-linecap="round"/>'),
 'bag': g(f'<path d="M20 34h60l-6 54H26z" fill="#e4572e" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M36 34c0-14 6-20 14-20s14 6 14 20" fill="none" stroke="{K}" stroke-width="4"/>'),
 'receipt': g(f'<path d="M28 10h44v80l-7-5-7 5-7-5-7 5-7-5-7 5-2-1z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M36 28h28M36 40h28M36 52h18" stroke="#9aa" stroke-width="4" stroke-linecap="round"/><path d="M36 68h28" stroke="{K}" stroke-width="4"/>'),
 'noodles': g(f'<path d="M14 48h72c0 20-16 34-36 34S14 68 14 48z" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M24 48c4-10 10-10 12 0M40 48c4-14 10-14 12 0M56 48c4-10 10-10 12 0" stroke="#e8b04b" stroke-width="4" fill="none"/><path d="M60 14l16 32M70 12l12 32" stroke="#8a5a3a" stroke-width="4"/>'),
 'boba': g(f'<path d="M28 30h44l-6 58H34z" fill="#e8cfa9" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="24" y="24" width="52" height="8" rx="3" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M56 6l-6 22" stroke="#e4572e" stroke-width="6" stroke-linecap="round"/><circle cx="42" cy="78" r="4" fill="#3b2412"/><circle cx="52" cy="80" r="4" fill="#3b2412"/><circle cx="60" cy="74" r="4" fill="#3b2412"/><circle cx="46" cy="70" r="4" fill="#3b2412"/>'),
 'chicken': g(f'<path d="M30 66c-12-6-12-30 8-40 18-8 38 4 36 22-2 16-20 26-44 18z" fill="#d9883a" stroke="{K}" stroke-width="3"/><path d="M30 66l-12 14M24 74l-8-2M24 74l2 8" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'),
 'salad': g(f'<path d="M14 50h72c0 18-16 32-36 32S14 68 14 50z" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="34" cy="44" r="9" fill="#7bc67e" stroke="{K}" stroke-width="2"/><circle cx="52" cy="40" r="10" fill="#4caf50" stroke="{K}" stroke-width="2"/><circle cx="68" cy="45" r="7" fill="#e4572e" stroke="{K}" stroke-width="2"/>'),
 'dish': g(f'<ellipse cx="50" cy="62" rx="38" ry="14" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M28 58c4-14 40-14 44 0" fill="#d9883a" stroke="{K}" stroke-width="3"/><path d="M40 30c-4-6 4-10 0-16M54 30c-4-6 4-10 0-16" stroke="#999" stroke-width="3" fill="none"/>'),
 'menu': g(f'<rect x="22" y="12" width="56" height="76" rx="5" fill="#fff3d6" stroke="{K}" stroke-width="3"/><path d="M32 30h36M32 44h28M32 58h32M32 72h22" stroke="#b9775a" stroke-width="4" stroke-linecap="round"/>'),
 'chili': g(f'<path d="M30 30c30-6 46 14 44 34-2 16-18 22-26 14 10-6 12-30-18-40z" fill="#e53935" stroke="{K}" stroke-width="3"/><path d="M30 30c-6-4-6-12 2-16" stroke="#4caf50" stroke-width="5" fill="none" stroke-linecap="round"/>'),
 'pig': g(f'<circle cx="50" cy="52" r="30" fill="#f6a6c1" stroke="{K}" stroke-width="3"/><ellipse cx="50" cy="60" rx="12" ry="8" fill="#f9c6d7" stroke="{K}" stroke-width="3"/><circle cx="46" cy="60" r="2" fill="{K}"/><circle cx="54" cy="60" r="2" fill="{K}"/><circle cx="38" cy="44" r="3" fill="{K}"/><circle cx="62" cy="44" r="3" fill="{K}"/>'),
 'doctor': g(f'<rect x="16" y="16" width="68" height="68" rx="14" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M50 30v40M30 50h40" stroke="#e53935" stroke-width="12"/>'),
 'pill': g(f'<rect x="14" y="36" width="72" height="28" rx="14" fill="#fff" stroke="{K}" stroke-width="3" transform="rotate(-30 50 50)"/><path d="M50 36v28" stroke="{K}" stroke-width="3" transform="rotate(-30 50 50)"/><rect x="14" y="36" width="36" height="28" rx="14" fill="#e4572e" stroke="{K}" stroke-width="3" transform="rotate(-30 50 50)"/>'),
 'thermo': g(f'<rect x="42" y="12" width="16" height="56" rx="8" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="50" cy="74" r="13" fill="#e53935" stroke="{K}" stroke-width="3"/><rect x="47" y="30" width="6" height="40" fill="#e53935"/>'),
 'factory': g(f'<path d="M10 86V46l20 12V46l20 12V46l20 12V22h12v64z" fill="#9fb8d6" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="18" y="66" width="10" height="10" fill="#fff59d"/><rect x="38" y="66" width="10" height="10" fill="#fff59d"/><rect x="58" y="66" width="10" height="10" fill="#fff59d"/><path d="M76 16c4-6 10 0 14-6" stroke="#999" stroke-width="3" fill="none"/>'),
 'gear': g(f'<path d="M44 10h12l2 10 8 4 8-6 8 8-6 8 4 8 10 2v12l-10 2-4 8 6 8-8 8-8-6-8 4-2 10H44l-2-10-8-4-8 6-8-8 6-8-4-8-10-2V44l10-2 4-8-6-8 8-8 8 6 8-4z" fill="#b0bec5" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="50" cy="50" r="12" fill="#fff" stroke="{K}" stroke-width="3"/>'),
 'button': g(f'<rect x="18" y="52" width="64" height="26" rx="6" fill="#ccc" stroke="{K}" stroke-width="3"/><ellipse cx="50" cy="50" rx="22" ry="12" fill="#e53935" stroke="{K}" stroke-width="3"/><path d="M50 14v18M42 24l8 8 8-8" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'),
 'light': g(f'<rect x="34" y="10" width="32" height="74" rx="8" fill="#3b3b3b" stroke="{K}" stroke-width="3"/><circle cx="50" cy="28" r="9" fill="#e53935"/><circle cx="50" cy="48" r="9" fill="#555"/><circle cx="50" cy="68" r="9" fill="#555"/><path d="M50 84v8" stroke="{K}" stroke-width="4"/>'),
 'clock': g(f'<circle cx="50" cy="50" r="34" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M50 28v22l14 10" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/>'),
 'alarm': g(f'<circle cx="50" cy="54" r="28" fill="#f5c542" stroke="{K}" stroke-width="3"/><path d="M50 38v16l10 8" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M22 28l12-10M78 28L66 18" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M34 82l-6 8M66 82l6 8" stroke="{K}" stroke-width="4"/>'),
 'calendar': g(f'<rect x="16" y="20" width="68" height="64" rx="6" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="16" y="20" width="68" height="16" fill="#e4572e" stroke="{K}" stroke-width="3"/><path d="M32 12v14M68 12v14" stroke="{K}" stroke-width="4"/><text x="50" y="72" font-size="26" text-anchor="middle" font-family="Arial" font-weight="700" fill="{K}">10</text>'),
 'coffee': g(f'<path d="M20 36h50v30c0 12-10 20-25 20S20 78 20 66z" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M70 44h6a8 8 0 0 1 0 16h-6" fill="none" stroke="{K}" stroke-width="3"/><rect x="24" y="40" width="42" height="8" fill="#7a4a2a"/><path d="M36 26c-4-6 4-8 0-14M50 26c-4-6 4-8 0-14" stroke="#999" stroke-width="3" fill="none"/>'),
 'glove': g(f'<path d="M30 86V44l-8-14c-2-6 6-10 10-4l6 10V18c0-6 8-6 8 0v18V14c0-6 8-6 8 0v22V18c0-6 8-6 8 0v20-10c0-6 8-6 8 0v36c0 12-6 22-18 22z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
 'box': g(f'<path d="M14 34l36-16 36 16v38L50 88 14 72z" fill="#d9a066" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M14 34l36 16 36-16M50 50v38" stroke="{K}" stroke-width="3" fill="none"/>'),
 'tag': g(f'<path d="M14 50L46 18h36v36L50 86z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="68" cy="32" r="6" fill="#fff" stroke="{K}" stroke-width="3"/>'),
 'magnify': g(f'<circle cx="42" cy="42" r="24" fill="#dff5ff" stroke="{K}" stroke-width="5"/><path d="M60 60l24 24" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M32 42l7 7 13-14" stroke="#0f8a5f" stroke-width="5" fill="none" stroke-linecap="round"/>'),
 'warn': g(f'<path d="M50 12l40 72H10z" fill="#f5c542" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M50 38v22" stroke="{K}" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="72" r="4" fill="{K}"/>'),
 'nosmoke': g(f'<circle cx="50" cy="50" r="36" fill="#fff" stroke="#e53935" stroke-width="7"/><rect x="24" y="46" width="44" height="10" fill="#ddd" stroke="{K}" stroke-width="2"/><rect x="60" y="46" width="10" height="10" fill="#e4572e"/><path d="M24 24l52 52" stroke="#e53935" stroke-width="7"/>'),
 'exit': g(f'<rect x="12" y="24" width="76" height="52" rx="6" fill="#2e9d5b" stroke="{K}" stroke-width="3"/><circle cx="40" cy="36" r="5" fill="#fff"/><path d="M40 42l-6 14 8 4-4 10M40 46l10 6M34 56l-8 6" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M60 50h18l-6-6M78 50l-6 6" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'),
 'moon': g(f'<path d="M62 14a34 34 0 1 0 22 52A28 28 0 0 1 62 14z" fill="#f5e08a" stroke="{K}" stroke-width="3"/><circle cx="24" cy="24" r="2" fill="{K}"/><circle cx="84" cy="30" r="2" fill="{K}"/>'),
 'heart': g(f'<path d="M50 84S14 62 14 36a18 18 0 0 1 36-6 18 18 0 0 1 36 6c0 26-36 48-36 48z" fill="#e53935" stroke="{K}" stroke-width="3"/>'),
 'chat': g(f'<path d="M14 22h72v44H44L26 82V66H14z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="34" cy="44" r="4" fill="{K}"/><circle cx="50" cy="44" r="4" fill="{K}"/><circle cx="66" cy="44" r="4" fill="{K}"/>'),
 'smile': g(f'<circle cx="50" cy="50" r="34" fill="#f5c542" stroke="{K}" stroke-width="3"/><circle cx="38" cy="42" r="4" fill="{K}"/><circle cx="62" cy="42" r="4" fill="{K}"/><path d="M34 58c8 12 24 12 32 0" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'),
 'cry': g(f'<circle cx="50" cy="50" r="34" fill="#f5c542" stroke="{K}" stroke-width="3"/><path d="M32 42h12M56 42h12" stroke="{K}" stroke-width="4" stroke-linecap="round"/><path d="M36 48v16M64 48v16" stroke="#5bb4f0" stroke-width="5" stroke-linecap="round"/><path d="M38 70c8-8 16-8 24 0" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'),
 'water': g(f'<path d="M40 10h20v10l6 8v58H34V28l6-8z" fill="#cfeaff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="34" y="44" width="32" height="20" fill="#5bb4f0"/>'),
 'person': g(f'<circle cx="50" cy="30" r="14" fill="#f3d9b1" stroke="{K}" stroke-width="3"/><path d="M22 88c0-20 12-32 28-32s28 12 28 32z" fill="#6fa8dc" stroke="{K}" stroke-width="3"/>'),
 'boss': g(f'<circle cx="50" cy="30" r="14" fill="#f3d9b1" stroke="{K}" stroke-width="3"/><path d="M22 88c0-20 12-32 28-32s28 12 28 32z" fill="#3b3b3b" stroke="{K}" stroke-width="3"/><path d="M50 58l-6 10 6 18 6-18z" fill="#e53935"/>'),
 'thumbs': g(f'<path d="M28 46h14l10-26c8 0 12 6 10 14l-4 12h20c6 0 8 6 6 10l-8 26c-2 4-4 6-8 6H42l-14-4z" fill="#f3d9b1" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="12" y="44" width="16" height="42" fill="#6fa8dc" stroke="{K}" stroke-width="3"/>'),
 'sofa': g(f'<rect x="14" y="40" width="72" height="30" rx="8" fill="#9c6ade" stroke="{K}" stroke-width="3"/><rect x="8" y="48" width="14" height="28" rx="5" fill="#9c6ade" stroke="{K}" stroke-width="3"/><rect x="78" y="48" width="14" height="28" rx="5" fill="#9c6ade" stroke="{K}" stroke-width="3"/><path d="M20 76v8M80 76v8" stroke="{K}" stroke-width="4"/>'),
}

KEYS = [('印表機','printer'), ('卡紙','printer'), ('列印','printer'), ('電腦','laptop'), ('電子郵件','laptop'), ('檔案','laptop'), ('密碼','laptop'), ('會議','chat'), ('開會','chat'), ('面試','person'), ('履歷','person'), ('出差','calendar'), ('特休','calendar'), ('年假','calendar'), ('海鮮','fish'), ('魚','fish'), ('蝦','fish'), ('水果','fruit'), ('蘋果','fruit'), ('香蕉','fruit'), ('芒果','fruit'), ('西瓜','fruit'), ('鳳梨','fruit'), ('葡萄','fruit'), ('芭樂','fruit'), ('榴槤','fruit'), ('餅乾','cookie'), ('蛋糕','cookie'), ('點心','cookie'), ('巧克力','cookie'), ('零食','cookie'), ('麵包','cookie'), ('洋芋片','cookie'), ('青菜','veg'), ('蔬菜','veg'), ('高麗菜','veg'), ('紅蘿蔔','veg'), ('洋蔥','veg'), ('番茄','veg'), ('空心菜','veg'), ('花椰菜','veg'), ('苦瓜','veg'), ('蔥','veg'), ('糖','boba'), ('冰塊','boba'), ('少冰','boba'), ('綠茶','boba'), ('奶茶','boba'), ('手搖飲','boba'), ('雞肉','chicken'), ('雞腿','chicken'), ('豬肉','pig'), ('夢想','star'), ('目標','mountain'), ('堅持','mountain'), ('一步','mountain'), ('樓梯','mountain'), ('字幕','book'), ('聲調','book'), ('筆畫','book'), ('語言','book'), ('中文老師','book'), ('健身房','thumbs'), ('運動','thumbs'), ('棉被','bed'), ('床','bed'), ('起床','alarm'), ('薪水','bill'), ('早安','sun'),   # (substring in sentence tokens, icon) — checked against each word
 ('髒話','warn'), ('罵','cry'), ('煩','cry'), ('討厭','cry'), ('塞車','bus'), ('颱風','rain'), ('蚊子','roach'), ('外送','scooter'), ('排隊','person'), ('薯條','dish'), ('耳機','phone'), ('網路','phone'), ('毛巾','shirt'), ('鑰匙','house'), ('機車','scooter'),
 ('比特幣','coin'), ('加密貨幣','coin'), ('狗狗幣','coin'), ('幣','coin'), ('股票','chart'), ('股市','chart'), ('投資','chart'), ('基金','chart'), ('利息','chart'), ('利率','chart'), ('複利','chart'),
 ('分期','calendar'), ('借','bill'), ('欠','bill'), ('還','bill'), ('貸款','bank'), ('詐騙','warn'), ('騙人','warn'), ('紅包','bill'),
 ('救護車','doctor'), ('急診','doctor'), ('喉嚨','thermo'), ('咳嗽','thermo'), ('鼻','thermo'), ('噴嚏','thermo'), ('感冒','thermo'), ('頭暈','cry'), ('拉肚子','cry'), ('藥師','pill'), ('處方箋','doc'), ('藥袋','pill'),
 ('牙齒','smile'), ('抽血','doctor'), ('診','doctor'), ('昏倒','warn'), ('撞','warn'), ('血','warn'),
 ('蛋糕','calendar'), ('禮物','box'), ('玩具','box'), ('書包','bag'), ('學校','house'), ('公園','sun'), ('牛奶','water'), ('果汁','water'), ('青菜','salad'), ('西瓜','salad'), ('湯','noodles'),
 ('電影','phone'), ('訊息','phone'), ('貼圖','phone'), ('群組','phone'), ('照片','phone'), ('約會','heart'), ('女朋友','heart'), ('笑容','smile'), ('漂亮','heart'), ('可愛','heart'), ('眼睛','smile'),
 ('阿嬤','person'), ('小孩','person'), ('兒子','person'), ('爸爸','person'), ('怪物','roach'), ('恐龍','roach'), ('故事','doc'), ('夢','moon'), ('外套','shirt'), ('褲子','shirt'), ('雨傘','rain'), ('冷','ac'),
 ('ATM','atm'), ('提款機','atm'), ('匯率','chart'), ('匯','plane'), ('寄','plane'), ('換成','swap'), ('換錢','swap'), ('外幣','swap'), ('美金','bill'), ('美元','bill'), ('臺幣','bill'), ('小鈔','bill'), ('大鈔','bill'), ('鈔','bill'),
 ('錢包','wallet'), ('錢','bill'), ('塊','coin'), ('薪水','bill'), ('薪資單','receipt'), ('加班費','coin'), ('手續費','coin'), ('帳號','card'), ('卡片','card'), ('提款卡','card'), ('刷卡','card'), ('健保卡','card'),
 ('悠遊卡','card'), ('密碼','card'), ('銀行','bank'), ('行員','bank'), ('網路銀行','phone'), ('手機','phone'), ('護照','passport'), ('居留證','passport'), ('表格','doc'), ('填','doc'), ('文件','doc'), ('請假單','doc'),
 ('簽名','pen'), ('寫','pen'), ('存摺','doc'), ('存','piggy'), ('豬公','piggy'), ('餘額','chart'), ('明細表','receipt'), ('收據','receipt'), ('帳單','receipt'), ('轉帳','phone'), ('飛機','plane'), ('回國','plane'), ('國','plane'),
 ('房租','house'), ('房子','house'), ('房間','bed'), ('押金','coin'), ('房東','house'), ('床','bed'), ('睡','bed'), ('冷氣','ac'), ('垃圾車','truck'), ('蟑螂','roach'), ('貓','cat'), ('狗','dog'), ('衣服','shirt'), ('曬','sun'),
 ('捷運','train'), ('火車站','train'), ('公車','bus'), ('車','bus'), ('機車','scooter'), ('騎','scooter'), ('安全帽','helmet'), ('迷路','pin'), ('地圖','pin'), ('哪裡','pin'), ('下雨','rain'), ('落湯雞','rain'),
 ('超市','bag'), ('買','bag'), ('袋子','bag'), ('牛肉麵','noodles'), ('泡麵','noodles'), ('珍珠奶茶','boba'), ('飲料','boba'), ('炸雞','chicken'), ('沙拉','salad'), ('臭豆腐','dish'), ('菜','dish'), ('便當','dish'),
 ('飯','dish'), ('菜單','menu'), ('辣','chili'), ('豬肉','pig'), ('醫生','doctor'), ('護士','doctor'), ('掛號','doctor'), ('藥','pill'), ('發燒','thermo'), ('暖爐','thermo'), ('頭痛','cry'), ('過敏','warn'),
 ('工廠','factory'), ('機器','gear'), ('師傅','gear'), ('按鈕','button'), ('按','button'), ('紅燈','light'), ('打卡機','clock'), ('打卡','clock'), ('遲到','clock'), ('分鐘','clock'), ('小時','clock'), ('鬧鐘','alarm'),
 ('號','calendar'), ('星期','calendar'), ('週末','calendar'), ('生日','calendar'), ('咖啡','coffee'), ('手套','glove'), ('箱','box'), ('產品','box'), ('不良品','box'), ('標籤','tag'), ('檢查','magnify'), ('品管','magnify'),
 ('數','magnify'), ('尺寸','magnify'), ('滑','warn'), ('小心','warn'), ('受傷','warn'), ('緊急','exit'), ('出口','exit'), ('抽菸','nosmoke'), ('夜班','moon'), ('月亮','moon'), ('晚上','moon'), ('晚安','moon'),
 ('喜歡','heart'), ('愛','heart'), ('你好','chat'), ('說','chat'), ('問','chat'), ('中文','chat'), ('高興','smile'), ('笑','smile'), ('開心','smile'), ('快樂','smile'), ('哭','cry'), ('難過','cry'), ('水','water'),
 ('沙發','sofa'), ('老闆','boss'), ('組長','boss'), ('同事','person'), ('朋友','person'), ('室友','person'), ('媽媽','person'), ('弟弟','person'), ('人','person'), ('好吃','thumbs'), ('吃','dish'),
]
SUBDEF = {'開會':'chat','Email與訊息':'laptop','跟主管報告':'chart','同事相處':'person','請假與出差':'calendar','面試與新工作':'person','電腦與印表機':'laptop','開會開到睡著':'bed','主管的訊息':'chat','辦公室生存術':'laptop','印表機的脾氣':'printer','下班前五分鐘':'alarm','面試大考驗':'person','肉類和海鮮':'fish','蔬菜':'veg','水果':'fruit','點心餅乾':'cookie','市場買菜':'bag','點餐':'menu','點飲料':'boba','不吃什麼':'warn','肉食主義':'chicken','青菜的敵人':'veg','水果控':'fruit','零食是我的朋友':'cookie','市場阿姨':'bag','點餐困難症':'menu','手搖飲人生':'boba','早安打氣':'sun','努力與堅持':'mountain','跌倒再站起來':'mountain','相信自己':'star','工作加油':'thumbs','學中文加油':'book','早上起不來':'alarm','明天再努力':'bed','運動三分鐘':'thumbs','雞湯喝太多':'dish','為了薪水':'bill','中文好難':'book','匯款':'plane','換錢':'swap','匯率':'chart','ATM 操作':'atm','銀行開戶':'bank','存款與提款':'piggy','打招呼與自我介紹':'chat','買東西':'bag','吃飯點餐':'dish','交通':'bus','租房子與住家':'house',
 '看醫生':'doctor','上下班與打卡':'clock','工作安全':'helmet','機器操作':'gear','品質檢查':'magnify','請假':'calendar','薪水與加班':'bill',
 '借錢與還錢':'bill','利息':'chart','分期付款':'calendar','投資與股票':'chart','加密貨幣':'coin','常見症狀':'thermo','掛號與健保卡':'card','看診':'doctor','藥局拿藥':'pill','急診':'doctor'}
CATBG = {'日常生活':('#ffe9a8','#fff6d8'), '工廠':('#cfe3f2','#eef6fc'), '金融':('#cdeedd','#ecfaf2'),
 '醫療':('#d9ecf7','#f1f8fd'), '搭訕約會':('#ffd6dc','#fff0f2'), '朋友問候':('#e3dcf7','#f4f1fd'), '阿嬤語錄':('#f7e0c8','#fdf3e8'), '跟小孩說話':('#d8f0c8','#eefae6'), '抱怨':('#e6e1d8','#f5f2ec'), '實用髒話':('#ffd9c2','#fff0e6'), '每日激勵':('#fff1b8','#fffadf'), '食物':('#ffe0c7','#fff3e8'), '辦公室':('#d9e8f5','#eef5fb')}
FUNDEF = {'日常生活':'smile','工廠':'factory','金融':'coin','醫療':'doctor','搭訕約會':'heart','朋友問候':'chat','阿嬤語錄':'dish','跟小孩說話':'smile','抱怨':'cry','實用髒話':'warn','每日激勵':'star','食物':'dish','辦公室':'laptop'}

def icons_for(s):
    words = [t[0] for t in s['t'] if len(t) > 1 or t[0] == 'ATM']
    order = [s['f']] + [w for w in words if w != s['f']]
    found = []
    for w in order:
        for key, ic in KEYS:
            if key in w and ic not in found:
                found.append(ic); break
    if not found:
        found.append(SUBDEF.get(s['s'], FUNDEF[s['c']]))
    return found[:3]

def svg_for(s):
    rnd = random.Random(s['id'])
    bg, bg2 = CATBG[s['c']]
    ic = icons_for(s)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 240" width="400" height="240">',
             f'<rect width="400" height="240" fill="{bg}"/>',
             f'<circle cx="{rnd.randint(40,360)}" cy="{rnd.randint(30,210)}" r="{rnd.randint(70,110)}" fill="{bg2}"/>']
    if s['v'] == 'fun':
        for _ in range(14):
            c = rnd.choice(['#e4572e', '#f5c542', '#5b8def', '#4caf7d', '#9c6ade'])
            x, y = rnd.randint(8, 392), rnd.randint(8, 232)
            parts.append(f'<rect x="{x}" y="{y}" width="8" height="4" rx="1" fill="{c}" transform="rotate({rnd.randint(0,180)} {x} {y})"/>')
    # main icon, big and slightly tilted
    tilt = rnd.randint(-8, 8) if s['v'] == 'fun' else 0
    parts.append(f'<g transform="translate(120 30) rotate({tilt} 90 90) scale(1.8)">{ICONS[ic[0]]}</g>')
    if len(ic) > 1:
        parts.append(f'<circle cx="320" cy="70" r="46" fill="#fff" stroke="{K}" stroke-width="3"/><g transform="translate(286 36) scale(.68)">{ICONS[ic[1]]}</g>')
    if len(ic) > 2:
        parts.append(f'<circle cx="74" cy="176" r="38" fill="#fff" stroke="{K}" stroke-width="3"/><g transform="translate(46 148) scale(.56)">{ICONS[ic[2]]}</g>')
    parts.append('</svg>')
    return ''.join(parts)

ph = {}
stats = {}
for s in D['S']:
    ph[s['id']] = svg_for(s)
    stats[icons_for(s)[0]] = stats.get(icons_for(s)[0], 0) + 1
# all placeholder drawings in one file (easy to upload); real images go in images/ID.webp + images/index.json
json.dump(ph, open(f'{OUT}/placeholders.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if not os.path.exists(f'{OUT}/index.json'):
    json.dump({}, open(f'{OUT}/index.json', 'w'))
print(len(ph), 'placeholder svgs;', len(stats), 'distinct main icons used')
print(sorted(stats.items(), key=lambda x: -x[1])[:12])
