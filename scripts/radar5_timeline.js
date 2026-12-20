    const tl = gsap.timeline({ paused: true });
    // v5: перенос таймлайна 40 → 60 с: старт каждого движения переносится по сегментам, короткие движения сохраняют скорость, длинные растягиваются
    const SEG = [[0,0],[3.05,5],[5.5,9],[11.8,19],[14.2,24],[16.95,30],[20.0,34],[25.2,42],[31.0,50.5],[34.0,54],[36.4,56.4],[40,60]];
    const M = t => { for (let i = 1; i < SEG.length; i++) if (t <= SEG[i][0]) { const a = SEG[i-1], b = SEG[i]; return a[1] + (t - a[0]) * (b[1] - a[1]) / (b[0] - a[0]); } return t + 20; };
    const K = t => { for (let i = 1; i < SEG.length; i++) if (t < SEG[i][0]) { const a = SEG[i-1], b = SEG[i]; return (b[1] - a[1]) / (b[0] - a[0]); } return 1; };
    let MAP = true;
    const fix = (v, p) => { if (!MAP || typeof p !== "number") return v; if (v && typeof v.duration === "number" && v.duration > .8) return { ...v, duration: v.duration * K(p) }; return v; };
    const _to = tl.to.bind(tl), _fromTo = tl.fromTo.bind(tl), _set = tl.set.bind(tl);
    tl.to = (t, v, p) => _to(t, fix(v, p), MAP && typeof p === "number" ? M(p) : p);
    tl.fromTo = (t, a, v, p) => _fromTo(t, a, fix(v, p), MAP && typeof p === "number" ? M(p) : p);
    tl.set = (t, v, p) => _set(t, v, MAP && typeof p === "number" ? M(p) : p);
    tl.fromTo("#grain", { x: 0, y: 0 }, { x: -70, y: -50, duration: 40, ease: "none" }, 0);
    const R0 = document.getElementById("root").getBoundingClientRect();
    const P = (id, dy) => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left - R0.left + r.width / 2, r.top - R0.top + r.height / 2 + (dy || 0)]; };
    const PL = (id, dy, fx) => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left - R0.left + r.width * (fx || .45), r.top - R0.top + r.height * .55 + (dy || 0)]; };
    // камера: точка p окна встаёт в центр кадра с увеличением s
    const cam = (p, s, t, d) => tl.to("#win", { scale: s, x: -s * (p[0] - 960), y: 40 - s * (p[1] - 500), duration: d || .6, ease: "power3.inOut" }, t);
    const camReset = (t, d) => tl.to("#win", { scale: 1, x: 0, y: 0, duration: d || .5, ease: "power3.inOut" }, t);
    const sub = (id, a, b) => { tl.fromTo(id, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .3, ease: "power3.out" }, a); tl.to(id, { opacity: 0, y: -10, duration: .2 }, b - .2); };
    const move = (x, y, t, d) => { tl.to("#cur", { x: x, duration: d, ease: "power3.inOut" }, t); tl.to("#cur", { y: y, duration: d, ease: "back.out(1.1)" }, t); };
    const click = (t, sel) => { tl.to("#cur", { scale: .8, duration: .07, transformOrigin: "0 0" }, t); tl.to("#cur", { scale: 1, duration: .12 }, t + .08); if (sel) { tl.to(sel, { scale: .94, duration: .07 }, t); tl.to(sel, { scale: 1, duration: .25, ease: "back.out(3)" }, t + .08); } };
    const cnt = (el, to, t, d, f) => { const o = { v: 0 }; tl.to(o, { v: to, duration: d, ease: "power2.out", onUpdate: () => { document.getElementById(el).textContent = f ? f(o.v) : Math.round(o.v); } }, t); };
    const type = (el, s, t, d) => { const o = { n: 0 }; _to(o, { n: s.length, duration: d, ease: "none", onUpdate: () => { document.getElementById(el).textContent = s.slice(0, Math.round(o.n)); } }, M(t)); };
    const page = (id, nav, a, b) => { tl.fromTo(id, { opacity: 0, x: 70 }, { opacity: 1, x: 0, duration: .45, ease: "expo.out" }, a); tl.to(id, { opacity: 0, x: -60, duration: .3, ease: "power2.in" }, b - .3);
      if (nav) { tl.set(nav, { className: "it on" }, a); tl.set(nav, { className: "it" }, b); } };
    const pop = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: .6, y: 12 }, { opacity: 1, scale: 1, y: 0, duration: .38, ease: "back.out(2.6)" }, t);
    // курсор в экранных координатах при текущей камере (s, точка p в центре): x' = 960 + s*(x-960) - s*(p-960) ...
    const scr = (q, p, s) => [960 + s * (q[0] - p[0]), 540 + s * (q[1] - p[1])];
    const curOn = (q, t) => { tl.set("#cur", { x: q[0], y: q[1] }, t); tl.to("#cur", { opacity: 1, duration: .1 }, t); };
    const curOff = t => tl.to("#cur", { opacity: 0, duration: .12 }, t);

    // координаты элементов (до анимаций)
    const PP = id => { const r = document.getElementById(id).parentElement.getBoundingClientRect(); return [r.left - R0.left + r.width / 2, r.top - R0.top + r.height / 2]; };
    const F1 = PP("typ"), CATS = P("c2"), C1 = PL("c1"), TGL = P("tgl", -120), BT = PL("bT", -120), BTc = P("bT", -120), BS = PL("bS", -250), ASK = P("ask", -250);
    const F3 = PP("typ3"), BA = PL("bA"), RES = P("res3"), F4 = PP("typ4"), SLD = P("sk1"), BP = PL("bP"), F5 = PP("typ5"), CHC = P("chc"), TABS = P("s3t"), FU = P("furl");

    // 0–3,1 ХУК: радар находит каналы
    tl.set("#s0", { opacity: 1 }, 0);
    tl.fromTo("#rad", { scale: .6 }, { scale: 1.05, duration: 3.1, ease: "power2.out" }, 0);
    tl.fromTo("#sweep", { rotation: 0 }, { rotation: 640, duration: 3.1, ease: "none" }, 0);
    [["#q1", .45], ["#q2", .8], ["#q3", 1.15], ["#q4", 1.5]].forEach(([q, t]) => { tl.fromTo(q, { opacity: 0, scale: .2 }, { opacity: 1, scale: 1, duration: .4, ease: "back.out(2.6)" }, t);
      tl.fromTo(q + " i", { opacity: .9, scale: 1 }, { opacity: 0, scale: 2.4, duration: .7, ease: "power2.out" }, t); });
    tl.fromTo("#hc", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: .3 }, .4); cnt("hcn", 41, .45, 2.1);
    tl.fromTo("#ht span", { opacity: 0, y: 60, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: .45, stagger: .12, ease: "power3.out" }, .7);
    tl.to("#s0", { scale: 2.6, opacity: 0, duration: .4, ease: "power2.in", transformOrigin: "1150px 600px" }, 2.75);
    // 3,1–5,5 карточки вылетают с радара
    tl.set("#s1", { opacity: 1 }, 3.05); tl.to("#s1", { opacity: 0, scale: 1.06, duration: .3 }, 5.25);
    ["#f1", "#f2", "#f3", "#f4"].forEach((s, i) => tl.fromTo(s, { opacity: 0, left: 760, top: 460, scale: .3, rotation: 0 }, { opacity: 1, left: [120, 1370, 160, 1330][i], top: [110, 100, 720, 700][i], scale: 1, rotation: (i % 2 ? 3 : -3), duration: .6, ease: "expo.out" }, 3.1 + i * .08));
    [["fx1", 114], ["fx2", 78], ["fx3", 38], ["fx4", 186]].forEach(([e, v], i) => cnt(e, v, 3.25 + i * .08, .9, x => "×" + Math.round(x)));
    tl.fromTo("#bl", { opacity: 0, scale: .85 }, { opacity: 1, scale: 1, duration: .4, ease: "back.out(2)" }, 3.6);

    // окно
    tl.fromTo("#win", { opacity: 0, scale: .8, y: 90 }, { opacity: 1, scale: 1, y: 0, duration: .5, ease: "expo.out" }, 5.4);
    // 5,5–11,8 ПОИСК НИШ
    page("#p1", "#n1", 5.5, 11.8); 
    cam(F1, 1.55, 5.75, .6); type("typ", "как жили люди в древности", 6.0, 1.0);
    cam(CATS, 1.3, 7.0, .55);
    curOn([1500, 1000], 7.0); move(...scr(C1, CATS, 1.3), 7.1, .45); click(7.65, "#c1"); tl.set("#c1", { className: "cat on" }, 7.7);
    tl.fromTo("#tgl .sel", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: .25, stagger: .04 }, 7.85);
    tl.to("#p1in", { y: -120, duration: .55, ease: "power3.inOut" }, 8.1); cam(TGL, 1.35, 8.1, .55);
    cam(BTc, 1.5, 8.9, .5); move(...scr(BT, BTc, 1.5), 8.95, .45); click(9.55, "#bT");
    tl.fromTo("#ask", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35, ease: "power3.out" }, 9.7);
    tl.to("#p1in", { y: -250, duration: .5, ease: "power3.inOut" }, 9.95);
    tl.to("#bT", { opacity: 0, duration: .15 }, 10.2); tl.to("#bS", { opacity: 1, duration: .15 }, 10.2);
    cam(ASK, 1.45, 9.95, .5); move(...scr(BS, ASK, 1.45), 10.4, .4); click(10.95, "#bS");
    camReset(11.2, .45); curOff(11.2);
    tl.fromTo("#flash", { opacity: 0, clipPath: "inset(0 100% 0 0)" }, { opacity: .5, clipPath: "inset(0 0% 0 0)", duration: .25, ease: "power2.in" }, 11.45);
    tl.to("#flash", { opacity: 0, clipPath: "inset(0 0 0 100%)", duration: .25, ease: "power2.out" }, 11.7);
    // 11,8–17 РЕЗУЛЬТАТЫ
    tl.fromTo("#p2", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, ease: "expo.out" }, 11.8); tl.to("#p2", { opacity: 0, duration: .3 }, 16.9);
    
    tl.fromTo("#ovc", { opacity: 0, y: -30, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(2)" }, 11.9); tl.to("#ovc", { opacity: 0, y: -20, duration: .2 }, 13.85);
    cnt("ov1", 50, 12.0, 1.4); cnt("ov2", 41, 12.0, 1.4);
    cnt("nv", 50, 12.0, 1.4); cnt("nc", 41, 12.0, 1.4); cnt("nq", 52, 12.0, 1.6);
    tl.to("#b1", { width: "100%", duration: .7, ease: "power1.inOut" }, 12.0); tl.to("#b2", { width: "100%", duration: .9, ease: "power1.inOut" }, 12.5);
    tl.set("#tagI", { display: "none" }, 13.4); tl.set("#tagD", { display: "inline" }, 13.4); tl.to("#bars", { opacity: 0, height: 0, duration: .25 }, 13.45);
    cam(TABS, 1.35, 13.3, .5);
    cnt("s1t", 4, 13.3, .6, v => Math.round(v) + " кан. · " + Math.round(v * 1.5) + " видео"); cnt("s3t", 1, 13.5, .4, v => Math.round(v) + " кан. · " + Math.round(v) + " видео"); cnt("s4t", 1, 13.5, .4, v => Math.round(v) + " кан. · " + Math.round(v) + " видео");
    camReset(14.05, .4);
    tl.fromTo("#chc", { opacity: 0, y: 160, rotationX: 18 }, { opacity: 1, y: 0, rotationX: 0, duration: .6, ease: "expo.out" }, 14.2); tl.to("#chc", { opacity: 0, duration: .25 }, 16.85);
    tl.to("#chc", { scale: 1.3, y: -175, duration: .6, ease: "power3.inOut" }, 14.6);
    cnt("v103", 103, 14.9, .6); cnt("v425", 42.5, 15.1, .7, v => v.toFixed(1).replace(".", ",") + " тыс.");
    tl.to("#ks", { borderColor: "#c8963e", duration: .2 }, 14.9); tl.to("#kv", { borderColor: "#c8963e", duration: .2 }, 15.2);
    tl.fromTo("#x186", { scale: 1 }, { scale: 1.8, duration: .25, ease: "back.out(3)", transformOrigin: "100% 50%" }, 15.9); tl.to("#x186", { scale: 1.35, duration: .3 }, 16.15);
    // 17–20 ВДОХ: ×1 → ×186
    tl.fromTo("#lt", { opacity: 1, clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: .4, ease: "power3.inOut" }, 16.95);
    cnt("la", 186, 17.3, 1.1, v => "×" + Math.max(1, Math.round(v)));
    tl.fromTo("#la", { scale: 1 }, { scale: 1.18, duration: .15, yoyo: true, repeat: 1 }, 18.4);
    tl.to("#lb1", { width: "1%", duration: .4, ease: "power2.out" }, 17.9); tl.to("#lb2", { width: "760px", duration: .9, ease: "power3.out" }, 18.2);
    tl.to("#lt", { clipPath: "inset(0 0 0 100%)", duration: .4, ease: "power3.inOut" }, 19.7);
    // 20–25,2 АНАЛИЗ НИШИ
    page("#p3", "#n2", 20.0, 25.2); 
    cam(F3, 1.5, 20.0, .5); type("typ3", "youtube.com/@ControlShift", 20.2, .55); pop("#ch1", 20.85);
    curOn([1500, 1000], 20.9); move(...scr(BA, F3, 1.5), 21.0, .4); click(21.45, "#bA"); curOff(21.7);
    tl.fromTo("#res3", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, ease: "expo.out" }, 21.6);
    cam(RES, 1.3, 21.8, .6);
    tl.fromTo("#y1", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: .3 }, 22.1); tl.fromTo("#y2", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: .3 }, 22.45);
    ["#tl1", "#tl2", "#tl3", "#tl4"].forEach((s, i) => tl.fromTo(s, { opacity: 0, y: 24, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(2)" }, 22.8 + i * .15));
    cnt("v652", 65.2, 22.95, .8, v => v.toFixed(1).replace(".", ",") + " тыс.");
    camReset(24.8, .4);
    // 25,2–31 КОНТЕНТ-ПЛАН
    page("#p4", "#n3", 25.2, 31.0); 
    cam(F4, 1.45, 25.2, .5); type("typ4", "youtube.com/@ControlShift", 25.4, .5); pop("#ch4", 25.95);
    cam(SLD, 1.4, 26.15, .5);
    const sl = (i, val, max, txt, t) => { const o = { v: 0 }; tl.to(o, { v: val, duration: .55, ease: "power2.inOut", onUpdate: () => { const p = o.v / max * 100; document.getElementById("sf" + i).style.width = p + "%"; document.getElementById("sk" + i).style.left = p + "%"; document.getElementById("sv" + i).textContent = txt(o.v); } }, t); };
    sl(1, 23, 40, v => Math.round(v), 26.4); sl(2, 7, 30, v => Math.round(v) + " дн.", 26.75);
    curOn([1600, 1000], 26.6); move(...scr(BP, SLD, 1.4), 26.7, .4); click(27.2, "#bP"); curOff(27.45);
    camReset(27.35, .45);
    tl.fromTo("#planbox", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .4, ease: "expo.out" }, 27.4);
    ["#pl1", "#pl2", "#pl3"].forEach((s, i) => tl.fromTo(s, { opacity: 0, x: 90 }, { opacity: 1, x: 0, duration: .45, ease: "expo.out" }, 27.7 + i * .3));
    tl.to("#p4", { y: -250, duration: 1.4, ease: "power2.inOut" }, 28.4);
    tl.to("#win", { scale: 1.18, x: 60, y: -40, duration: 2.0, ease: "sine.inOut" }, 28.4); camReset(30.5, .4);
    // 31–33,9 СЛЕЖКА → каналы влетают в радар
    page("#p5", "#n5", 31.0, 33.0); 
    cam(F5, 1.5, 31.0, .5); type("typ5", "youtube.com/@daxterru", 31.2, .5); pop("#w1", 31.75); pop("#w2", 31.95); pop("#w3", 32.15);
    camReset(32.5, .4); tl.to("#win", { opacity: .2, filter: "blur(6px)", duration: .35 }, 32.6);
    tl.fromTo("#mrad", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .45, ease: "back.out(1.6)" }, 32.7);
    tl.fromTo("#msw", { rotation: 0 }, { rotation: 540, duration: 1.6, ease: "none" }, 32.7);
    ["#m1", "#m2", "#m3"].forEach((s, i) => tl.fromTo(s, { opacity: 0, y: 380, x: (i - 1) * 260, scale: .7 }, { opacity: 1, y: 0, x: 0, scale: 1, duration: .5, ease: "expo.out" }, 32.85 + i * .12));
    tl.to("#mrad", { opacity: 0, scale: 1.3, duration: .3 }, 34.0);
    // 34–36,6 ЛЕНТА НАХОДОК
    tl.to("#win", { opacity: 1, filter: "blur(0px)", duration: .3 }, 34.0);
    page("#p6", "#n4", 34.0, 36.6); 
    ["#r0", "#r1", "#r2"].forEach((s, i) => tl.fromTo(s, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .35, ease: "expo.out" }, 34.3 + i * .22));
    tl.fromTo("#tg", { opacity: 0, x: 140, scale: .9 }, { opacity: 1, x: 0, scale: 1.15, duration: .45, ease: "back.out(1.8)" }, 34.9); tl.to("#tg", { opacity: 0, x: 60, duration: .25 }, 36.3);
    tl.to("#win", { scale: 1.12, duration: 1.8, ease: "sine.inOut" }, 34.5);
    tl.to("#win", { scale: .9, opacity: 0, y: 40, duration: .3, ease: "power2.in" }, 36.35);
    MAP = false;
    sub("#u1", 9.3, 12.6);
    sub("#u1b", 12.6, 15.4);
    sub("#u1c", 15.4, 18.9);
    sub("#u2a", 19.2, 23.9);
    sub("#u2", 24.2, 29.8);
    sub("#u3", 34.3, 38.0);
    sub("#u3b", 38.0, 41.8);
    sub("#u4", 42.3, 46.6);
    sub("#u4b", 46.6, 50.3);
    sub("#u5", 50.8, 53.8);
    sub("#u6", 54.3, 56.3);
    MAP = true;
    // 36,6–40 ФИНАЛ
    tl.set("#s9", { opacity: 1 }, 36.5);
    tl.fromTo("#frad", { opacity: 0, scale: .5 }, { opacity: .55, scale: 1, duration: .6, ease: "expo.out" }, 36.5); tl.fromTo("#fsw", { rotation: 0 }, { rotation: 700, duration: 3.5, ease: "none" }, 36.5);
    tl.fromTo("#flogo", { scale: .3, rotation: -140, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: .65, ease: "back.out(1.6)" }, 36.6);
    tl.fromTo("#fnm", { y: 40, opacity: 0, filter: "blur(10px)" }, { y: 0, opacity: 1, filter: "blur(0px)", duration: .45, ease: "power3.out" }, 36.9);
    tl.fromTo("#ffr", { scale: .7, opacity: 0 }, { scale: 1, opacity: 1, duration: .4, ease: "back.out(2.4)" }, 37.3);
    tl.fromTo("#furl", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: .4, ease: "expo.out" }, 37.65);
    curOn([1350, 1010], 37.9); move(FU[0] + 10, FU[1] + 8, 37.95, .5); click(38.55, "#furl");
    ["#rp1", "#rp2"].forEach((r, i) => tl.fromTo(r, { opacity: .9, scale: 1 }, { opacity: 0, scale: 60, duration: .9, ease: "power2.out" }, 38.6 + i * .15));
    tl.to("#furl", { boxShadow: "0 0 0 16px rgba(227,182,95,.25), 0 20px 60px rgba(227,182,95,.45)", duration: .3 }, 38.6);
    window.__timelines["radar5"] = tl;
