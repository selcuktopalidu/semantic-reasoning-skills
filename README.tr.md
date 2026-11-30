# Semantic Reasoning Skills — Türkçe özet

Bu depo, yapay zekâ asistanlarının matematiksel mantık, doğal dil işleme, nedensel çıkarım ve bulanık mantık titizliğiyle akıl yürütmesini sağlayan açık kaynaklı **Agent Skills** paketleridir. Her skill, vardığı sonucu denetlenebilir bir **anlamsal akıl yürütme grafı** olarak gösterir. Skill'ler İngilizce yazılmıştır ama kullanıcıya onun dilinde, örneğin Türkçe, yanıt verirler.

## Ne yapar?

Her yanıt üç bölümden oluşur:

- **Cevap** ve kalibre edilmiş bir güven düzeyi.
- **Akıl yürütme grafı.** Kullanılan olgular, kurallar, çıkarım adımları, itirazlar ve sonuçlar Mermaid diyagramı olarak çizilir. İstenirse JSON biçiminde de verilir.
- **Nasıl ve neden.** Her adımın hangi yöntemle atıldığı ve o adımın burada neden geçerli olduğu anlatılır. Ayrıca sonucu en çok hangi öncüllerin taşıdığı (Shapley katkısı), rakip açıklamanın neden kaybettiği (karşıtsal açıklama) ve sonucu tersine çevirecek en küçük değişiklik (karşı-olgusal açıklama) gösterilir. Bu, açıklanabilir yapay zekâ (XAI) yaklaşımıdır: açıklama graftan hesaplanır ve graf üzerinden denetlenebilir.

## Skill'ler

| skill | alan |
|---|---|
| `semantic-reasoning-graph` | genel titiz akıl yürütme: argüman analizi, doğrulama, karar, nedensellik |
| `legal-reasoning` | hukuk: norm unsurları, subsumsiyon, yorum, normlar çatışması, idari işlemin unsurları (yetki, şekil, sebep, konu, maksat) |
| `medical-reasoning` | tıp: ayırıcı tanı, Bayes güncellemesi, olabilirlik oranları, kanıt değerlendirme |
| `financial-reasoning` | finans: muhasebe özdeşlikleri, oranlar, kâr kalitesi, değerleme, risk |
| `islamic-finance-reasoning` | İslami finans: akit şartları, riba, garar, kıyas, kaideler, tarama ve zekât |
| `proof-and-problem-solving` | bilimsel ispat ve soru çözme |
| `game-logic-workflow-audit` | oyun mantığı ve iş akışı denetimi (model denetleyiciyle) |
| `code-audit` | kod denetimi: sözleşmeler, kirli veri yolları, kanıta dayalı bulgular |
| `osint-analysis` | açık kaynak istihbaratı: kaynak derecelendirme, rakip hipotezler, doğrulama |
| `rwa-smart-contract-audit` | tokenize gerçek dünya varlıkları (fon, tahvil, hazine bonosu): zincir üstü kontrollerle zincir dışı hakların bağı |
| `stablecoin-audit` | stablecoin denetimi: rezerv ve uygun rezerv oranı, ihraç değişmezleri (model denetimiyle), çıpa ve kaçış riski |
| `blockchain-wallet-audit` | cüzdan denetimi: anahtar üretimi, saklama, "ne görüyorsan onu imzala", çoklu imza ve kurtarma |
| `tokenomics-audit` | tokenomik denetimi: arz hesabı, kilit açılımları, gerçek getiri ve sulandırma, teşvikler, kod ile belgelerin uyumu |
| `islamic-smart-contract-audit` | İslami akıllı sözleşme denetimi: kodda riba, garar ve meysir, şekil değil öz, yükseltme yönetişimi |
| `public-law-reasoning` | kamu hukuku: temel hakların sınırlanması, ölçülülük (elverişlilik, gereklilik, orantılılık), Alexy'nin ağırlık formülü, olağanüstü haller |
| `administrative-law-reasoning` | idare hukuku: idari işlemin beş unsuru (yetki, şekil, sebep, konu, maksat), takdir yetkisi, iptal ve tam yargı davaları, yürütmenin durdurulması, dava açma süresinin hesabı |
| `hospital-management` | hastane yönetimi: kuyruk olarak yatak ve hasta akışı (Little yasası, Erlang C), personel, kalite ve hasta güvenliği, değişikliklerin kesintili zaman serisiyle değerlendirilmesi |
| `university-management` | üniversite yönetimi: göstergeler ve teşvikler, araştırma değerlendirmesi (DORA, Leiden), öğretim kalitesi, yönetişim ve Goodhart etkisi |
| `startup-management` | startup yönetimi: nakit pisti, segment bazında birim ekonomisi, kohortlar, deneyler, pivot ya da devam kararı |
| `bank-personnel-management` | banka personel yönetimi: satış primleri ve davranış riski, ücretlendirme kuralları (EBA), iş gücü planlaması, adalet testleri, personel kontrolleri |
| `swot-analysis` | kanıta dayalı SWOT analizi: iç/dış sınıflandırma testi, TOWS stratejileri, duyarlılık analizli ağırlıklı seçim |
| `persona-analysis` | persona analizi: görüşmeler ve bulanık kümeleme (fuzzy c-means) ile kanıta bağlı personalar, persona büyüklüğü ve kapsama oranı |
| `educational-ai-agent-selection` | eğitimde yapay zekâ ajanı seçimi: kalıcı öğrenme tanımı, KVKK ve AB Yapay Zekâ Yasası kapıları, yayımlanmış deneylerden analoji, ölçütler ve randomize pilot |

## Kurulum

- **Claude:** *Customize › Skills › + › Create skill › Upload a skill* adımlarını izleyin ve `dist/` klasöründen zip dosyasını yükleyin. Kod çalıştırma özelliğinin açık olması gerekir.
- **Claude Code:**
  ```
  /plugin marketplace add selcuktopalidu/semantic-reasoning-skills
  /plugin install semantic-reasoning-suite@semantic-reasoning-skills
  ```
- **ChatGPT:** *Skills › Create › Upload from your computer* adımlarını izleyin (bu özellik planınızda varsa).
- **Codex, Copilot, Cursor, Gemini CLI ve diğerleri:** `npx skills add selcuktopalidu/semantic-reasoning-skills`
- **Skill desteği olmayan sohbet botları** (Custom GPT, Gemini Gem, yerel modeller): `portable/<skill>/instructions.md` dosyasını talimat alanına yapıştırın, `knowledge.md` dosyasını bilgi dosyası olarak yükleyin.

## Makaleler ve atıf

Her skill klasöründe yöntemi anlatan bir makale (`paper.md`) bulunur. Araştırmada kullanırsanız çerçeve makalesine atıf yapmanız rica olunur. BibTeX kaydı ve `CITATION.cff` için İngilizce README'ye bakın.

## Yazar

**Prof. Dr. Selçuk Topal** · Matematik Bölümü · İzmir Demokrasi Üniversitesi — [LinkedIn](https://www.linkedin.com/in/selcuktopal80) · [ORCID](https://orcid.org/0000-0001-7074-2569)

MIT lisansı ile yayımlanmıştır. Skill'ler hukukçu, hekim, mali danışman, şer'î kurul, araştırmacı ya da profesyonel güvenlik denetiminin yerini tutmaz; yönetim kararlarında da sorumluluk karar vericide kalır.
