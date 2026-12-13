# VOICE RATE — दूसरी दुकान को app देना (सिर्फ मालिक वाला)

दुकान वाला version: **https://ankushchhajed7-cmd.github.io/VOICE-RATE/voice-rate-shop/**
QR / Download page: **https://ankushchhajed7-cmd.github.io/VOICE-RATE/download/**

इसमें क्या है और क्या नहीं:
- ✔ बोलकर रेट, ✔ जाँच लिस्ट, खरीद रेट, Poster (उनकी दुकान का नाम), 🎙 आवाज़ सिखाएँ, हेल्पर मोड (PIN), Backup फाइल।
- ✖ Firebase नहीं: Sync, दुकान वाला फ़ोन, रोज़ का cloud Backup, "डालना बाकी" — सब बंद। Staff वाला code अंदर है पर उनके लिए बंद।
- ✖ आपका कुछ नहीं: आपका Firebase URL, shop code, Gemini key, PIN, रेट — कुछ भी नहीं जाता (data अलग key `voiceRate.shop.v1` में)।
- Chrome में link खोलें तो app नहीं चलता ("license वाले APK में चलता है")। सिर्फ license वाले APK में चलता है — कोई छूट नहीं।
  खुद देखना हो तो APK install करके अपने device code की key बनाएँ।

## एक बार (पहली बार) — APK बनाना
1. apk-factory → Actions → **Build APK** → Run workflow
   - URL: `https://ankushchhajed7-cmd.github.io/VOICE-RATE/voice-rate-shop/`
   - License: **yes**
   - Version: `1.0.0` (हर नए APK पर बढ़ाएँ)
   - App name: खाली छोड़ें (नाम "VOICE RATE" आएगा)
2. बन जाने पर Release में `VOICE RATE v1.0.0` दिखेगा (package `com.ankushnewvision.voicerateshop`)।
   Download page अपने आप यही सबसे नया APK दिखाता है — QR कभी नहीं बदलता।

app के अंदर का सुधार (index.html) अपने आप दुकान वाले version में भी आता है — नया APK सिर्फ तब चाहिए जब apk-factory में कुछ बदले।

## हर दुकानदार को देने के कदम
1. अपने फ़ोन में Download page खोलें (या VOICE RATE ⚙ → 📲 दूसरी दुकान को app दें → खोलें) और QR दिखाएँ।
   या "QR photo save करें" से photo WhatsApp पर भेजें।
2. दुकानदार QR scan करे → page खुले → **⬇ APK Download** → install (कदम page पर लिखे हैं: "इस स्रोत से अनुमति दें")।
3. App खोलते ही License screen पर **Device code** आएगा → वह WhatsApp से आपको भेजे।
4. आप apk-factory page पर 🔑 → app "VOICE RATE" चुनें → device code डालें → समय चुनें (महीना / साल / हमेशा) → key WhatsApp करें।
   ⚠ "Universal key" किसी को न दें — वह हर फ़ोन पर चलती है।
5. दुकानदार key डाले → Activate → app पूछेगा:
   - दुकान का नाम
   - Gemini key: उनके फ़ोन में screen पर 4 कदम हैं (aistudio.google.com/apikey → Create API key → copy → paste → Save + Test)
   - 4 अंक का मालिक PIN
6. पहली बार mic दबाने पर Allow।

## ध्यान दें
- उनका सारा data उनके फ़ोन में ही है। फ़ोन बदलें/app हटाएँ तो रेट जाएँगे — ⚙ → 💾 Backup लें (फाइल WhatsApp/Drive में रखें)।
- License key उसी फ़ोन पर चलती है (device code से बंधी)। फ़ोन बदले तो नया device code → नई key।
- page का code GitHub पर public है, इसलिए यह ताला पक्का नहीं — APK का license असली ताला है।
