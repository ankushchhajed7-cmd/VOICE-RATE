# VOICE RATE — STATE

Ankush Kirana ke liye voice rate app. Maalik bolkar product + rate daalta hai. Dukaan par baitha helper bolkar bhav poochta hai, aur app bolkar batata hai.

## Version history
| Version | Date | Kya hua |
|---|---|---|
| v2.0.7 | 13 Dec 2026 | Ankush: v2.0.6 sahi chal raha. Gemini ne "मिर्ची" ko "ओम मुरलीची" suna; unhone English me "mirchi" type kiya (Marathi type nahi aata). Ab: (1) naam ke box (✔ list, naya/badlo) me English type → Marathi: niche sujhav chips (Google Input Tools mr, 2.5s timeout; offline apne niyam `trLocal`), space/comma ya box chhodte hi shabd badalta, Save par bhi. Units (ml, kg, gm…) English hi rehte. Asli English chahiye to grey chip dabao. Search me bhi English → Marathi. Settings switch '✍ English में टाइप → मराठी'. (2) Purane English naam ek baar Marathi me ("ओम mirchi" → ओम मिर्ची). (3) Sudhaar yaad: `p.fix` = galat suna POORA naam, sirf hubahu milaan (fuzzy nahi), kisi asli product ke naam se takraye to nahi judta — Ankush ki shart: "मुरली तेल" par asar nahi. ✔ list par '🧠 सुना … → याद से …' dikhta hai. Purane aliases ek baar fix me (fuzzy galti rokne ke liye). Firebase me `x` field. Test: test.js, test_q, test_real, test_race, naya test_tr pass. Phone keyboard par chips asli test baaki |
| v2.0.6 | 13 Dec 2026 | Ankush: v2.0.5 sahi chal raha, par save me ~39s (flash-latest 25s timeout, phir 3.8-flash). Ab tez: `raceModels` — sabse tez non-lite model turant, 3s me jawab na aaye ya pehla fail ho to flash-lite bhi; jo pehle sahi JSON (items array) de wahi, baaki abort. Har model ka samay `S.gLat` me yaad (slow/429/5xx = 30000), agli baar sabse tez pehle. Lite kabhi main nahi banta. Owner silence 2.5s→1.5s (helper 1.2s). Aawaz ke aage-peeche ki chuppi kaat kar chhoti WAV. Settings me '⚡ तेज़ जवाब' switch (default on). gemFetch ko extra `sig`. Test: test.js all pass, test_q, test_real, naya test_race (main atka → lite se 3.7s me jawab) pass. Asli Gemini par samay abhi naapna baaki |
| v2.0.5 | 13 Dec 2026 | Ankush ki Gemini jaanch (APK, v2.0.3): models list 0.2s ✔ (51 models); gemini-2.5-flash → 404 "no longer available" 0.2s (yani net/POST theek); gemini-flash-latest, 3.8-flash, 3.7-flash → cfg 0 (thinkingBudget 0) par 15s+ slow. Nateeja: Gemini 3 thinkingBudget nahi maanta, der tak sochta hai. Ab: `isGen3` (version ≥3 ya *latest*) → CFG_NEW: thinkingLevel minimal → low → …; purane → CFG_OLD (budget 0). Har model 25s, kul 80s, candidates = top 3 + best flash-lite, 404 wala model list se bahar. Mode q ab sirf net error par (slow par nahi). Settings reset (`gVer` 2.0.5). Test 41/41 + uske case ka simulation pass |
| v2.0.4 | 13 Dec 2026 | (1) Ankush: bolne ke 2 sec baad apne aap save — ✔ list ab 2 sec countdown ke baad khud Save (sab row me rate ho tab), list chhoone par rukti hai, Settings "⏱ 2 सेकंड बाद अपने आप Save" (`auto2`, default on; purana `autoSave` hataya). (2) v2.0.3 bhi APK me timeout (sab model). Shak: `x-goog-api-key` header wali request (CORS preflight) phone/APK me atakti hai. Ab doosra tarika `gMode=q`: key URL me, koi extra header nahi (simple request). Pehla tarika 8 sec me na chale to apne aap B, phir yaad. Jaanch me dono tarike alag dikhte. Timeout par kaaran + model card. Test 39/39 + header-hang test pass (mock) |
| v2.0.3 | 13 Dec 2026 | v2.0.2 me bhi asli phone par "समय पर जवाब नहीं" (35 sec). Firebase sync theek chala (net theek). Ab: models list se 4 candidate (`gModels`, pehle stable gemini-flash-latest / gemini-2.5-flash / gemini-2.0-flash agar list me ho), har model 15 sec; dheema/404/429/5xx/400 → agla model; jo chala vo `gModel` me pehle. Config har model ka alag (`gCfgBy`). Kul deadline 55 sec. Intezaar me model ka naam. Settings me **🔍 Gemini जाँच**: models list samay + har model ka chhota sawal (cfg, second, HTTP error) screen par. Purane versions ka chuna model ek baar reset (`gVer`). Test 36/36 (mock) |
| v2.0.2 | 12 Dec 2026 | Gemini "समझ रहा है" par atak raha tha (Ankush ka screenshot). Ab: thinking kam se kam (thinkingBudget 0 → thinkingLevel minimal → low → bina JSON, jo chale `gCfg2` me yaad), har request 20 sec, kul 35 sec deadline, body padhne tak timeout (pehle body read par timeout nahi tha), intezaar me second ginti, mic dobara dabakar radd, jawab ka samay engLbl me + `gLastSec`. Test 33/33 (mock) |
| v2.0.1 | 12 Dec 2026 | Screen sthir: Ankush ke screenshot me header (sync pill, ⚙) screen se bahar tha aur page sideways hil raha tha, settings bhi kat rahi thi. Header 2 line me: upar logo + naam + (मालिक, ⟳, ⚙), neeche patli line me version + time + sync. html/body overflow-x hidden, background fixed layer (background-attachment fixed hataya), settings/jaanch list 100vw ke andar, chalti chamak (sheen) aur mic pulse band. Test 28/28 |
| v2.0.0 | 12 Dec 2026 | **Gemini AI aawaz**: 16kHz WAV → Gemini generateContent (key header me, sirf phone me). Ek saath kai product: naam + bikri rate + kharid rate + unit, JSON me. Model apne aap chuna jata hai (key ki models list se sabse naya "flash", lite/tts/live nahi), config fallback (thinkingConfig/JSON mode na chale to bina). Save se pehle **✔ jaanch list** (har row: naya/purana product chuno, rate/kharid/unit sudharo, ✕ hatao). Purana product AI "match" + apni sound-matching se. **Kharid rate** (sirf maalik ko, list me margin). **Firebase Realtime DB sync** (REST + EventSource, koi SDK nahi): maalik PUT `vr/<shopCode>`, dukaan phone live sunta hai. Kharid rate Firebase par nahi jata. **Dukaan wala link** (#staff=…, WhatsApp share), PIN screen par "yeh dukaan wala phone hai". Naya **gold-silver mirror logo** (chrome mic + gold ring + ₹), maskable icon, apple icon, favicon, splash screen, mirror buttons + sheen. Sarvam + worker.js hataye. jsdom test: 28/28 pass |
| v1.2.0 | 26 Nov 2026 | Recording ab MediaRecorder/WebM nahi — AudioContext se kachchi awaaz (PCM) pakadkar 16kHz mono 16-bit WAV banti hai (APK WebView ki WebM Sarvam reject karta tha: "Invalid audio file" 400). Dheemi awaaz auto-boost (max 8x). Sarvam 400/500/net par Sarvam band nahi hota (sirf 401/403/429 par free voice). Sarvam ka asli error card me. Test: Ankush ki asli awaaz (video se) fake mic me → WAV 16k sahi, "साखर पासष्ट रुपये किलो" → साखर ₹65/किलो |
| v1.1.3 | 26 Nov 2026 | Mic error card me asli error (name + message) — APK mic debug ke liye. apk-factory me MODIFY_AUDIO_SETTINGS add hua (26 Nov 3:32 PM), uske baad wala APK chahiye |
| v1.1.2 | 26 Nov 2026 | APK me mic error (NotReadable/NotAllowed) par card: Android Settings → Microphone Allow, screen recorder band, app dobara kholo |
| v1.1.1 | 26 Nov 2026 | APK support: APK me jawab ANVAlert.speak (Android TTS) se; APK me free voice nahi chalti to "Sarvam चालू करें" message; mic error ka asli kaaran (permission / mic busy / not found). apk-factory me runtime mic permission fix (feature-mic-permission) ke saath use karo |
| v1.1.0 | 26 Nov 2026 | Sarvam AI voice (saaras:v4, product naam keyterms me — sabse naye 50), Settings: on/off, API key (sirf phone me), "sirf maalik ke liye" (default on), Mode सामान्य/मिक्स, Proxy URL, Test button, istemaal ka hisaab (₹30/ghanta). Bolkar rukne ke 1.3 sec baad apne aap band. Sarvam fail (key/credit/net) → apne aap free voice. worker.js = Cloudflare proxy (sirf zaroorat ho to) |
| v1.0.3 | 26 Nov 2026 | Naya version turant: own files hamesha bina HTTP-cache ke network se (no-store), sw.js updateViaCache none, khulte hi GitHub par naya version check karke peela banner "नया version आ गया — यहाँ दबाएं" |
| v1.0.2 | 25 Nov 2026 | Header me version number + ⟳ Refresh button (cache saaf karke naya version laata hai, rates safe rehte hain) |
| v1.0.1 | 25 Nov 2026 | Video test ke baad number fix: "14 से 60" = 1460 (से/सो = सौ), ₹ se number nahi tootta, Marathi "चौदाशे/एकशे" hundreds, galat likhe number (पासेस्टर = 65) ka andaaza, rate na sunaai de to saaf message, main screen par हिंदी/मराठी button |
| v1.0.0 | 25 Nov 2026 | Pehla build: voice se rate set, purana rate replace, naya product seedha add, Maalik (PIN) / Helper mode, voice se bhav poochna + bolkar jawab, smart matching (Hindi + Marathi), galti sudhar se seekhna (alias), NEW tag + merge, backup/restore, Gold-Silver design, PWA offline |

## Files
- `index.html`: poora app (single file, vanilla JS)
- `SETUP.md`: Gemini key + Firebase + dukaan phone ke kadam (Hindi)
- `manifest.json`, `sw.js` (network-first; Gemini/Firebase calls cache nahi)
- Icons: `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `apple-touch-icon.png`, `favicon-32.png` (PIL script se bane, 2048px se chhote)
- Data phone ke `localStorage` me rehta hai (key `voiceRate.v1`)

## Settings / decisions
- Voice (v2.0.0): Gemini key ho to Gemini AI (recording 16kHz WAV, maalik: 2.5 sec chup ya button = band, max 60 sec; helper: 1.5 sec, max 15 sec). Key na ho / galat ho to browser ki free voice (Web Speech API, `hi-IN`/`mr-IN`) — usme bhi ab ✔ list.
- Settings keys: `gKey`, `gModel`, `gCfg`, `gUses`, `autoSave` (default off), `dbUrl`, `shop` (ak + 14 random), `device` ('staff' = dukaan phone), `syncDirty`.
- Firebase data: `vr/<shop>` = {p:{id:{n,r,u,a,c,t}}, t, v}. Rules: root band, `vr/$shop` read/write sirf jab code 10+ akshar. Code jaanne wala likh bhi sakta hai (sirf apne staff ko link do).
- Number samajhna: digits, Hindi + Marathi number words (1–99), सौ/शंभर/हजार, सवा/डेढ़/दीड/ढाई/अडीच/साढ़े/पौने, दीडशे/दोनशे… compound.
- Matching: Devanagari → roman → sound-alike key (श/ष/स, मात्रा, aspirate h, double letters) + Levenshtein.
  - Rate set: score ≥ 0.78 → purana product update, warna **seedha naya product** (bina pooche).
  - Bhav poochna: score ≥ 0.60 → jawab (partial naam bhi chalega, jaise "तेल" → "फॉर्च्यून तेल").
- Purana rate **delete** hota hai (history nahi rakhi). Sirf turant Undo ke liye ek step yaad rehta hai.
- "1 किलो" = unit. "100 ग्राम" jaisa pack size naam ka hissa banta hai.
- Galat product pakda gaya → "गलत प्रोडक्ट? बदलें" → sahi chuno → suna hua naam alias ban jata hai (agli baar seedha sahi).
- NEW tag 7 din tak (ya maalik ke tap/edit karne tak). Duplicate ho to Edit → Merge.
- Helper mode: koi edit/add/delete nahi. Maalik mode me wapas jaane ke liye PIN chahiye.
- Repo ka naam VOICE-RATE.
- Har app me upar version number + Refresh button (Ankush ka standing rule).

- APK (apk-factory WebView): free Google voice nahi chalti; Sarvam (getUserMedia) chalega jab apk-factory runtime mic permission maange (fix: apk-factory branch feature-mic-permission). TTS APK me ANVAlert.speak se.
- APK aur Chrome wala app apna data alag-alag rakhte hain (Backup/Restore se le ja sakte ho).

## Pending / next
- Ankush ka asli test: Gemini key + Firebase setup (SETUP.md), phir dukaan me Hindi-Marathi mix bolkar 10–20 product. Galat pakde to example bhejna — prompt sudharenge.
- Asli Gemini API aur asli mic is build me test nahi ho paye (sirf mock test) — pehle din dhyan se dekhna.
- APK ke liye apk-factory me native voice + TTS bridge (Android SpeechRecognizer + TextToSpeech), agar APK chahiye.
- Real dukaan test: Hindi vs Marathi language setting me se kaunsi zyada sahi pakadti hai.
