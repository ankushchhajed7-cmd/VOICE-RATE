# VOICE RATE v2.0.0 — एक बार का Setup (Android फ़ोन से)

## 1) Gemini AI key (मुफ़्त) — मालिक के फ़ोन में
1. Chrome में **aistudio.google.com** खोलें और अपने Google account से sign in करें।
2. पहली बार खोलने पर Google की शर्तें दिखेंगी — पढ़कर आप खुद मंज़ूर करें।
3. बाएँ menu (☰) में **Get API key** दबाएं → **Create API key** दबाएं।
4. जो लंबी key दिखे (AIza… से शुरू), उसका **Copy** दबाएं।
5. VOICE RATE खोलें → ⚙ → **Gemini AI आवाज़** → key पेस्ट करें → **✔ Save + Test**।
6. "✔ Gemini जुड़ गया" दिखे तो काम हो गया। अब माइक के नीचे "🎯 Gemini AI आवाज़" लिखा आएगा।

- Billing / card की ज़रूरत नहीं। मुफ़्त सीमा में एक दुकान के रेट आराम से हो जाते हैं।
- मुफ़्त वाली key पर Google आपकी भेजी आवाज़ अपने AI सुधारने में इस्तेमाल कर सकता है (सिर्फ प्रोडक्ट के नाम और रेट जाते हैं)।
- Key सिर्फ आपके फ़ोन में रहती है, GitHub या Firebase पर नहीं जाती।

## 2) Firebase (मुफ़्त) — दुकान वाले फ़ोन पर रेट भेजने के लिए
1. Chrome में **console.firebase.google.com** खोलें → **Create a project** (नाम: `voice-rate`)। Google Analytics बंद रखें → **Create**।
2. बाएँ menu → **Build → Realtime Database** → **Create Database**।
3. Location: **Singapore (asia-southeast1)** → **Next** → **Start in locked mode** → **Enable**।
4. ऊपर **Rules** tab दबाएं, जो लिखा है सब हटाकर नीचे वाला पूरा पेस्ट करें → **Publish**:

```json
{
  "rules": {
    ".read": false,
    ".write": false,
    "vr": {
      "$shop": {
        ".read": "$shop.length >= 10",
        ".write": "$shop.length >= 10"
      }
    }
  }
}
```

5. **Data** tab पर वापस आएं। सबसे ऊपर एक URL लिखा है (जैसे `https://voice-rate-xxxx-default-rtdb.asia-southeast1.firebasedatabase.app`) — उसे Copy करें।
6. VOICE RATE (मालिक का फ़ोन) → ⚙ → **☁ ऑनलाइन Sync** → URL पेस्ट करें → **☁ Sync चालू करें**।
7. "✔ जुड़ गया" के बाद नीचे **दुकान वाला link** दिखेगा → **WhatsApp पर भेजें** दबाकर दुकान वाले फ़ोन पर भेजें।

## 3) दुकान वाला फ़ोन
1. WhatsApp में आया link **Chrome** में खोलें। ऐप अपने आप "🏪 दुकान" फ़ोन बन जाएगा और रेट आ जाएंगे।
2. Chrome menu (⋮) → **Add to Home screen** → ऐप का logo home screen पर आ जाएगा।
3. APK वाला ऐप हो तो: पहली बार PIN वाली screen पर **🏪 यह दुकान वाला फ़ोन है** दबाकर link पेस्ट करें।
4. दुकान वाला फ़ोन रेट बदल नहीं सकता, सिर्फ देख/पूछ सकता है। खरीद रेट वहाँ नहीं जाता।
5. दुकान वाले फ़ोन पर भी बोलकर पूछने के लिए उसी फ़ोन के ⚙ में Gemini key डाल सकते हैं (न डालें तो Chrome की free voice से पूछेगा)।

## ध्यान रखें
- आवाज़ की accuracy Gemini AI से आती है, और हर बार **Save से पहले ✔ जाँच लिस्ट** आती है — गलत हो तो वहीं सुधारें। यह 100% की guarantee नहीं है।
- दुकान वाला link जिसके पास होगा वह रेट देख सकता है — इसे सिर्फ अपने स्टाफ को भेजें।
