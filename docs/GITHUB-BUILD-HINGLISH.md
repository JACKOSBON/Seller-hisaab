# Seller Hisaab — GitHub se IPA banana (Hinglish guide)

## Repo me kya hai
- `index.html` — poori app (yahi asli file hai, edit yahi karna)
- `capacitor.config.json` + `package.json` — app ka naam **Seller Hisaab**, id `com.wemake.sellerhisaab`
- `.github/workflows/build-ios-unsigned.yml` — GitHub Actions par IPA banane wala workflow
- `.github/workflows/build-android.yml` — Poco ke liye APK wala workflow
- `resources/icon-1024.png.b64` — app icon (₹ + QR frame), build ke time PNG ban jata hai
- `scripts/patch-ios.py` — QR scan ke liye camera permission + icon lagata hai

## IPA build karna
1. GitHub repo kholo → **Actions** tab
2. Left side **Build iOS (Unsigned IPA)** → **Run workflow** → Run
3. 5-10 minute lagega. Run green ho jaye toh usi run page ke neeche
   **Artifacts** se **SellerHisaab-unsigned-ipa** download karo (zip ke andar `.ipa` hai)
4. Har `main` push par bhi build khud chal jayega

## iPhone par lagana (sideload)
Unsigned IPA seedha install nahi hoti. Do tareeke:
- **AltStore** (computer se ek baar setup, phir Wi-Fi se refresh) ya
- **Sideloadly** (computer se cable laga kar Apple ID se sign + install)

**Free Apple ID par app sirf 7 din chalti hai**, phir expire — AltStore se refresh
ya dobara sideload karna padta hai. Paid Apple Developer ($99/year) par 1 saal chalti hai.
App ka data (designs, entries) phone me hi rehta hai; refresh par data nahi udta,
lekin app delete karke dobara lagane par ud sakta hai — pehle app ke Designs tab
se **Backup download** kar lena.

## Android APK (Poco)
Actions → **Build Android APK** → Run workflow → Artifacts se APK download karke
phone me install karo ("Install unknown apps" allow karna padega).

## App update karna ho toh
Sirf `index.html` badal kar push kar do — workflow khud naya IPA/APK bana dega.
`www/` folder haath se mat banao, build ke time khud banta hai.
