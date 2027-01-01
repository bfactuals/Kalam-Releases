# Kalam

App downloads: [Releases](https://github.com/bfactuals/Kalam-Releases/releases)

Kalam reads `config.json` from here. Edit it on GitHub; phones pick the change up within a few minutes. No new APK is needed.

## Update सबको भेजना / रोकना

हर नया build पहले सिर्फ testing वालों को मिलता है। Test करने के बाद `config.json` में यह बदलें:

```
"sendToEveryone": true
```

- `false`: सिर्फ उन phones को मिलेगा जिनमें testing on है। बाकी सब अपने पिछले version पर रहेंगे।
- `true`: सबको app के अंदर update दिखेगा।

अपने phone पर testing on करने के लिए: Settings में version number को 7 बार दबाएँ।

## Links और popup

- `links`: Telegram, Instagram, YouTube. `url` बदलें, या छिपाने के लिए `"show": false` करें। खाली `url` वाला link app में नहीं दिखता।
- `welcome`: पहली बार app खोलने पर दिखने वाला popup। बंद करने के लिए `"show": false` करें।

## Kalam Pro: daam और संपर्क

`config.json` में सबसे नीचे `pro` है। Quotes `" "` के बीच में लिखें, बाकी कुछ न बदलें।

- `contact`: लोग Pro के लिए यहाँ लिखेंगे।
  - `instagram`: username, जैसे `"the.vikashkr"`
  - `whatsapp`: नंबर, जैसे `"9876543210"`
  - `telegram`: आपका अपना username (channel नहीं), जैसे `"@username"`
  - `email`: Gmail पता
  - जो खाली हो वो app में नहीं दिखता। तीनों खाली हों तो ऊपर वाले Telegram और Instagram links दिखते हैं।
- `upi`: UPI पता, जैसे `"naam@okaxis"`। खाली हो तो नहीं दिखता।
- `plans`: daam। `note` में छोटी सी बात लिख सकते हैं।
- `show`: `false` करने पर app में सब कुछ free हो जाता है और Pro कहीं नहीं दिखता।

यह file सबको दिखती है, इसलिए वही नंबर या email डालें जो लोगों को देना है।

`url`, `sha256`, `size` और `versionCode` अपने-आप भरते हैं, इन्हें न बदलें।
