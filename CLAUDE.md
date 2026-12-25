# PCAP Analiz Sitesi

Kullanıcı .pcap/.pcapng yükler, backend Scapy ile analiz eder, sonuç sayfasında
özet ve şüpheli davranış bulguları görünür. Kural tabanlıdır, yapay zeka modeli yok.

## Durum
Şu anki faz: Faz 4 (özet ve akış)

### Kaldığımız yer
- Biten: Faz 0, 1, 2, 3. `/upload`, `analyze_pcap` ile özet döndürüyor: paket sayısı,
  toplam bayt, protokoller. pcap olmayan dosyada 400 veriyor.
  `backend/make_sample.py`, git'e girmeyen `sample.pcap`'i üretir.
- Faz 4, Adım 1 bitti: analiz kodu `backend/analyzer.py`'de; özette süre, `top_ips`
  (kaynak IP) ve `top_ports` (hedef port) var. Henüz commit'lenmedi.
- Şu an: Adım 2, akış (flow) gruplama: `get_flow_key(packet)` ve özete `flows`.
  Akışlar çift yönlü: cevap paketi, konuşmayı başlatanın akışına eklenir.
- Sıradaki: commit, Faz 4 soruları, sonra Faz 5 (pytest).
- Bilinen eksikler: içinde hiç paket olmayan pcap'te süre hesabı (Faz 5'te testle
  gösterilecek), IPv6 adresleri, akış listesinde üst sınır (Faz 8).

Özgür yeni sohbette "kaldığımız yerden devam" derse Claude bu bölümü,
`git log`, `git status` ve ilgili kod dosyalarını okur; nerede olduğumuzu 2-3
cümleyle özetler ve sıradaki adımdan sürdürür. Bu bölüm kodla çelişirse kod
doğrudur. Claude bu bölümü her adım sonunda günceller.

## Teknoloji
- Backend: Python 3.14, FastAPI, Scapy (PcapReader), SQLite + SQLAlchemy, pytest
- Frontend: React + Vite, düz JavaScript
- Ortam: Windows, PowerShell, VS Code

## Çalışma kuralları
- Bu bir öğrenme projesi. Kodu Özgür yazar, Claude yönlendirir ve kontrol eder.
- Claude açıkça istenmedikçe dosya değiştirmez, paket kurmaz, commit/push yapmaz.
  Tek istisna bu dosya: CLAUDE.md'yi Claude günceller, commit'i Özgür atar.
- Adım düzeni: ne/neden, başka konudan örnek, görev, kontrol. Adımlar orta boy
  olsun: birbirine bağlı 2-3 iş tek adımda verilir, sonunda somut bir çıktı görünür.
- Commit her küçük adımda değil, bir özellik bitince atılır.
- Takılınca sıra: sözlü ipucu, benzer örnek, boşluklu iskelet. Tam cevap sadece
  "cevabı göster" denirse verilir.
- Kütüphane eklemeden önce sorulur. Önce en basit çalışan hal yazılır.
- Her faz sonunda durulur, 3 kısa soru sorulur, onay beklenir.
- Anlatım kısa, sade ve Türkçe olur.

## Güvenlik
- pcap güvenilmeyen girdidir: çalıştırılmaz, sadece ayrıştırılır.
- Parolalar maskelenir, gizli değerler .env içinde durur.
- Bulgular "şüpheli" diliyle yazılır, kesin hüküm verilmez.
- Korumalar (Faz 8) tamamlanmadan proje internete açılmaz.

## Fazlar
0 Kurulum, 1 Sunucu, 2 Dosya alma, 3 Paket sayma, 4 Özet ve akış, 5 pytest,
6 Veritabanı, 7 Arka plan analizi, 8 Korumalar, 9 Dedektörler, 10 React,
11 README ve temizlik, 12 Yayın

## Komutlar
Sanal ortamı etkinleştir (proje kökünde):
```powershell
.\backend\.venv\Scripts\Activate.ps1
```

Paketleri kur (backend içinde, ortam etkinken):
```powershell
python -m pip install -r requirements.txt
```

Sunucuyu başlat (backend içinde, ortam etkinken):
```powershell
uvicorn main:app --reload
```