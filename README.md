# Seller Hisaab — A to Z Collection (v2, minimal)

**Full app (IPA/APK):** Capacitor project ready hai — GitHub Actions se unsigned IPA
aur Android APK banta hai. Steps: `docs/GITHUB-BUILD-HINGLISH.md`

Bas profit/loss ka hisaab. Single-file `index.html`, offline, data phone me (localStorage).
Purani full version `index-v1-full.html` me backup hai.

## Flow (baar-baar likhna nahi padta)
1. **Designs tab** — design ek baar add karo: naam, selling rate, cost, per-piece kharcha
   (fees+shipping+packaging), customer return charge (default). Profit/piece khud calculate hota hai.
2. **📦 Order gaya** — date (aaj default), design select, phir niche **📷 QR scan** se parcel scan
   karte jao: har scan = 1 piece, quantity khud badhti hai aur QR ka code us design ke saath save
   ho jata hai. Ek QR do baar scan nahi hoga. Haath se quantity likhna bhi chalta hai.
3. Order entry par hi **✅ Delivered** aur **↩️ Return aaya** button hain (card par bhi, Edit ke andar bhi). Return button usi order ke design/quantity prefill karke return ko order se jod deta hai; order se zyada quantity return nahi ho sakti. Home par delivered pending/delivered pieces dikhte hain. Profit gaya par judta hai; return par sirf return charge minus hota hai.
4. **↩️ Return aaya** — upar bade **📷 QR scan karke return karo** button se parcel scan karo:
   code order se match karke design khud return me aa jata hai (return ho chuka QR dobara nahi hoga).
   Ya design select karke manually: kitne return, return type select:
   - **Customer return** — charge lagega (design ka default charge khud aa jata hai, badal sakte ho)
   - **Courier return** — free, charge ₹0
5. **Hisaab (Home)** — Aaj / Is mahine / 30 din / Sab time: gaye, return (customer/courier alag),
   net bike, return charge loss, net profit/loss, design-wise hisaab.

## Formula
- Profit/piece = selling rate − cost − per-piece kharcha
- Order gaya: + qty × profit/piece
- Return aaya: sirf − qty × return charge (profit minus nahi hota — Tauseef ka hisaab);
  courier return par charge ₹0, loss bhi ₹0.
- Rate badalne se purani entries nahi badalti (entry me rate snapshot save hota hai).

## Phone par
`index.html` kholo → "Add to Home Screen". Designs tab se backup download/restore hota hai.

## QR scan note
Live camera scan browser permission par hai (HTTPS par sabse achha chalta hai). Camera na khule toh
scanner me **📸 Photo se scan karo** hai — camera se QR ki photo lete hi code padh lega. Code haath
se type karne ka option bhi hai. QR decoder (jsQR, Apache-2.0) app file ke andar hi hai, offline chalta hai.
