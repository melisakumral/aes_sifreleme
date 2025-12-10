# AES (Advanced Encryption Standard) Şifreleme Rehberi

AES (Advanced Encryption Standard), günümüzde en yaygın kullanılan ve en güvenli kabul edilen simetrik blok şifreleme algoritmalarından biridir. 2001 yılında ABD Ulusal Standartlar ve Teknoloji Enstitüsü (NIST) tarafından FIPS 197 standardı olarak yayınlanmıştır.

AES'in ortaya çıkış nedeni, eski standart olan DES (Data Encryption Standard) algoritmasının 56 bitlik anahtar uzunluğunun modern işlem gücü karşısında brute-force yöntemlerle kırılabilir hale gelmesidir. DES’in geliştirilmiş versiyonu olan 3DES, güvenliği artırsa da performans açısından yetersizdir ve 64 bit blok boyutu modern güvenlik gereksinimlerini karşılamamıştır. Bu nedenle NIST, 1997 yılında yeni bir standart belirlemek üzere bir yarışma başlatmış ve Belçikalı kriptograflar Joan Daemen ve Vincent Rijmen’in geliştirdiği Rijndael algoritması seçilerek AES standardı oluşturulmuştur.

---

## 1. Neden AES’e İhtiyaç Duyuldu?

### 1.1 Eski Algoritmaların Zayıflıkları

**DES (Data Encryption Standard)**  
- 56 bitlik anahtar uzunluğu modern hesaplama gücüyle brute-force ile kırılabilir.  
- Günümüz güvenlik gereksinimlerini karşılamamaktadır.

**3DES (Triple DES)**  
- Güvenliği artırmak için DES üç kez ardışık uygulanır.  
- Performansı düşüktür ve işlem maliyeti yüksektir.  
- 64 bit blok yapısı modern kriptografik ihtiyaçlar için yetersizdir.

### 1.2 Yeni Standart Gereksinimi

- 1997’de NIST, daha güvenli ve verimli bir blok şifreleme algoritması geliştirmek için uluslararası yarışma başlattı.  
- Yarışmayı Rijndael algoritması kazandı.  
- 2001 yılında Rijndael’in belirli parametreleri AES adıyla standarda dönüştürüldü.

---

## 2. AES’in Temel Özellikleri

| Özellik              | Açıklama                                            |
|----------------------|------------------------------------------------------|
| Şifreleme Tipi       | Simetrik blok şifreleme                             |
| Blok Boyutu          | 128 bit (sabit)                                     |
| Anahtar Uzunlukları  | 128, 192, 256 bit                                   |
| Algoritma Yapısı     | Substitution-Permutation Network (SPN)              |
| Temel Mimarisi       | Rijndael algoritmasının sabit blok yapılandırması    |

AES, donanım ve yazılım seviyesinde yüksek performans sunan modern bir şifreleme standardıdır.

---

## 3. AES Nerelerde Kullanılır?

AES günümüzde birçok kritik güvenlik mekanizmasının merkezinde yer alır:

- Web trafiği şifrelemesi (TLS/SSL – HTTPS)  
- Kablosuz ağ güvenliği (WPA2, WPA3)  
- VPN protokolleri (IPsec, OpenVPN, WireGuard)  
- Disk şifreleme sistemleri (BitLocker, FileVault)  
- Dosya arşivleme araçları (7-Zip, WinRAR)  
- Uçtan uca şifreleme protokolleri (Signal, WhatsApp)  

---

## 4. AES Nasıl Çalışır?

AES, veriyi 4×4 baytlık bir state matrisi üzerinde işler.  
128 bitlik veri bloğu bu matrise yerleştirilerek işlem yapılır.

AES şifreleme süreci üç ana aşamadan oluşur:

### Başlangıç Adımı
- AddRoundKey

### Ana Turlar (10 / 12 / 14 kez)
- SubBytes  
- ShiftRows  
- MixColumns  
- AddRoundKey  

### Son Tur
- SubBytes  
- ShiftRows  
- AddRoundKey  
*(Son turda MixColumns uygulanmaz.)*

---

## 5. AES Tur (Round) İşlemleri

### 5.1 SubBytes  
Her bayt, Rijndael S-box tablosuna göre farklı bir değere dönüştürülür.  
Amaç: doğrusal olmayan karıştırma (confusion).

### 5.2 ShiftRows

| Satır | Kaydırma Miktarı |
|-------|------------------|
| 1. Satır | 0 bayt |
| 2. Satır | 1 bayt |
| 3. Satır | 2 bayt |
| 4. Satır | 3 bayt |

Amaç: veri yayılımı (diffusion).

### 5.3 MixColumns  
Her sütun, Galois Field ($GF(2^8)$) üzerinde sabit bir matrisle çarpılır.  
Amaç: sütun bazlı karıştırma ve yayılma.  
Not: Son turda uygulanmaz.

### 5.4 AddRoundKey  
State matrisi tur anahtarıyla XOR işlemine tabi tutulur.  
Amaç: anahtarın doğrudan şifreleme işlemine entegre edilmesi.

---

## 6. Anahtar Uzunlukları ve Tur Sayıları

| Anahtar Uzunluğu | AES Modu | Tur Sayısı |
|------------------|----------|------------|
| 128 bit          | AES-128  | 10         |
| 192 bit          | AES-192  | 12         |
| 256 bit          | AES-256  | 14         |

---

## 7. Tur Sayıları Neden Sabittir?

AES tur sayıları şu hedefler doğrultusunda sabitlenmiştir:

- Bilinen kriptoanaliz saldırılarına karşı yeterli güvenlik sağlamak  
- Fazla tur kullanımından doğacak performans kaybını önlemek  
- Güvenlik ve hız dengesini optimize etmek  

Daha az tur → AES hızlı fakat zayıf hâle gelir.  
Daha fazla tur → Güven artar ancak performans düşer.  
Bu nedenle 10 / 12 / 14 turluk yapı optimum güvenliği sağlar.

---

## 8. Zararlı Yazılımlarda AES Kullanımı

AES yalnızca güvenli yazılımlar tarafından değil, modern zararlı yazılımlar tarafından da yoğun biçimde kullanılmaktadır.

### 8.1 C2 İletişiminde Veri Şifreleme  
Keylogger, RAT ve stealer türü zararlılar, topladıkları verileri C2 sunucusuna göndermeden önce AES ile şifreler.

### 8.2 Yapılandırmaların (Config) Şifrelenmesi  
Formbook, Lokibot, Agent Tesla gibi zararlılar config dosyalarını AES ile şifreleyerek saklar.

### 8.3 Gömülü Payload ve Dosyaların Gizlenmesi  
Bazı zararlılar gömülü DLL, script veya binary payload’ları AES ile şifreleyip çalışma anında çözer.

### 8.4 Ransomware’de Dosya Şifreleme  
STOP/Djvu, REvil, LockBit gibi fidye yazılımları:  
- Dosyaları AES ile şifreler  
- AES anahtarını RSA ile tekrar şifreleyerek çözümü zorlaştırır

### 8.5 Malware’de Tipik AES Akışı

1. Anahtar oluşturma veya gömme  
2. Sabit veya rastgele IV kullanımı  
3. Veri üzerinde padding işlemi  
4. AES-CBC veya AES-CTR ile şifreleme  
5. Çıktının base64 veya hex formatına dönüştürülmesi  
6. Verinin network üzerinden gönderilmesi veya diske yazılması  

Bu projede kullanılan AES örneği, malware’lerdeki yaygın akışın güvenli ve anlaşılır bir implementasyonudur.

---

## 9. Sonuç

AES, modern kriptografinin temel taşlarından biridir. DES ve 3DES gibi eski algoritmaların sınırlamalarını aşarak hem güvenlik hem performans açısından sektör standardı olmuştur. AES’in çalışma yapısını anlamak yalnızca güvenli yazılım geliştirme açısından değil, aynı zamanda siber güvenlik, analiz ve tersine mühendislik alanlarında da kritik öneme sahiptir.
=======
# aes_sifreleme
>>>>>>> 6ddb659daf7e0511c5f7a333f57edafc7abf4b79
