INK='#23211e'
def man(c,dk,feat,x,label,sub):
    s=[]
    P=lambda d,w,col=c:f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    G=lambda *a:'<g filter="url(#clay)">'+''.join(a)+'</g>'
    top=feat.get('top');sh=feat.get('shorts')
    # legs, feet
    for q in (-1,1):
        s.append(G(P(f'M{300+q*46} 520 L{300+q*58} 640 L{300+q*60} 735',74), f'<ellipse cx="{300+q*72}" cy="762" rx="52" ry="25" fill="{feat.get("shoe",c)}"/>'))
    # torso
    T='M262 214 C215 226 172 228 156 262 C150 330 200 400 214 480 L212 535 Q300 575 388 535 L386 480 C400 400 450 330 444 262 C428 228 385 226 338 214 Z'
    s.append(G(f'<rect x="258" y="170" width="84" height="80" rx="30" fill="{c}"/>',f'<path d="{T}" fill="{c}"/>'))
    if not top:
        s.append(f'<g stroke="{dk}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"><path d="M205 330 Q250 372 294 336"/><path d="M395 330 Q350 372 306 336"/><path d="M300 350 V470"/><path d="M262 405 H338 M266 447 H334"/></g>')
    else:
        s.append(G(f'<path d="M232 222 C236 268 268 290 300 290 C332 290 364 268 368 222 L404 234 C398 290 412 322 428 338 C412 395 390 430 386 480 L388 530 Q300 568 212 530 L214 480 C210 430 188 395 172 338 C188 322 202 290 196 234 Z" fill="{top}"/>'))
        s.append('<text x="300" y="400" text-anchor="middle" font-family="Unbounded" font-weight="900" font-size="58" fill="#efe7d9">84</text>')
    if sh: s.append(G(f'<path d="M210 492 Q300 520 390 492 L404 648 Q352 664 310 646 L300 580 L290 646 Q248 664 196 648 Z" fill="{sh}"/>'))
    # arms on hips
    for q in (-1,1):
        s.append(G(P(f'M{300+q*146} 272 L{300+q*206} 392',80), P(f'M{300+q*206} 392 L{300+q*112} 484',58), f'<circle cx="{300+q*104}" cy="488" r="36" fill="{c}"/>'))
        if feat.get('band'): s.append(G(P(f'M{300+q*139} 421 L{300+q*172} 459',30,feat['band'])) )
    # head
    s.append(G(f'<ellipse cx="236" cy="142" rx="14" ry="20" fill="{c}"/><ellipse cx="364" cy="142" rx="14" ry="20" fill="{c}"/>',f'<path d="M238 122 C238 60 362 60 362 122 L358 168 C352 208 326 220 300 220 C274 220 248 208 242 168 Z" fill="{c}"/>'))
    if feat.get('head'): s.append(G(f'<path d="M237 104 Q300 88 363 104 L363 126 Q300 110 237 126 Z" fill="{feat["head"]}"/>'))
    s.append(f'<circle cx="275" cy="150" r="7" fill="{INK}"/><circle cx="325" cy="150" r="7" fill="{INK}"/>')
    s.append(f'<path d="M254 134 L288 138 M346 134 L312 138" stroke="{INK}" stroke-width="{feat.get("brow",10)}" stroke-linecap="round"/>')
    if feat.get('mus'):
        s.append(G(f'<path d="M300 172 C284 164 262 172 250 192 C268 198 288 196 300 186 C312 196 332 198 350 192 C338 172 316 164 300 172 Z" fill="{INK}"/>'))
    else: s.append(f'<path d="M282 186 Q304 198 322 182" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    if feat.get('whistle'):
        w=feat['whistle'];s.append(f'<path d="M256 222 Q270 300 300 326 Q330 300 344 222" stroke="{INK}" stroke-width="6" fill="none"/>'+G(f'<circle cx="298" cy="342" r="19" fill="{w}"/><rect x="298" y="323" width="42" height="17" rx="5" fill="{w}"/>')+f'<circle cx="298" cy="342" r="6" fill="{INK}"/>')
    return f'<g transform="translate({x} 60)"><ellipse cx="300" cy="786" rx="170" ry="16" fill="#000" opacity=".10"/>{"".join(s)}<text x="300" y="862" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="30" fill="{INK}">{label}</text><text x="300" y="902" text-anchor="middle" font-family="Manrope" font-weight="600" font-size="24" fill="#6d665b">{sub}</text></g>'
O='#d9653b'
m=[man('#93a884','#5f7353',{'band':O,'brow':14},0,'1. Зелёный','без одежды, оранжевые напульсники'),
man('#a9a69f','#74716b',{'shorts':'#2b2a28','head':O,'mus':1,'brow':13},590,'2. Серый с усами','повязка и шорты'),
man('#d3ab83','#a37a54',{'shorts':'#4d5a48','whistle':O,'brow':12},1180,'3. Бежевый','свисток и шорты'),
man('#93a884','#5f7353',{'top':'#2b2a28','shorts':'#2b2a28','head':O,'mus':1,'shoe':'#efe7d9','brow':13},1770,'4. Зелёный в форме','усы, повязка, номер 84')]
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="2380" height="1010" viewBox="0 0 2380 1010"><defs><filter id="clay" filterUnits="userSpaceOnUse" x="0" y="0" width="600" height="850" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="13" result="b"/><feDiffuseLighting in="b" surfaceScale="13" diffuseConstant="1.18" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="56"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="l" operator="arithmetic" k1=".85" k2=".2" k3="0" k4="0" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in"/></filter></defs><rect width="2380" height="1010" fill="#ece2d0"/>{"".join(m)}</svg>'''
open('h.html','w').write('<meta charset=utf8><style>@font-face{font-family:Unbounded;src:url(/home/user/Giolo-/assets/fonts/Unbounded_800ExtraBold.ttf);font-weight:100 900}@font-face{font-family:Manrope;src:url(/home/user/Giolo-/assets/fonts/Manrope_600SemiBold.ttf)}body{margin:0}</style>'+svg)
