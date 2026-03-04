import subprocess
import sys
import requests
import json
import time
import os

# Gerekli kütüphane kontrolü
try:
    import pyfiglet
except ImportError:
    print("HATA: Görsel şölen için 'pyfiglet' lazım.")
    print("Lütfen terminale 'pip install pyfiglet' yazıp kurun.")
    sys.exit()

# Renk Paleti (Cyber-Kitchen)
class Renkler:
    HEADER = '\033[95m' # Mor
    BLUE = '\033[94m'   # Mavi
    CYAN = '\033[96m'   # Cam Göbeği
    GREEN = '\033[92m'  # Parlak Yeşil
    YELLOW = '\033[93m' # Sarı
    RED = '\033[91m'    # Kırmızı
    ENDC = '\033[0m'    # Sıfırla
    BOLD = '\033[1m'    # Kalın
    GREY = '\033[90m'   # Gri

# AYARLAR
MODEL_ADI = "llama3" 
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# HAFIZA (Context)
SON_KOMUT = "Henüz komut çalıştırılmadı."
SON_CIKTI = "Henüz çıktı yok."

def daktilo_efekti(yazi, hiz=0.01):
    """Yazıları havalı bir şekilde harf harf yazar"""
    for harf in yazi:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def acilis_animasyonu():
    """SEToolkit tarzı profesyonel açılış ekranı"""
    os.system('clear')
    
    # Figlet Yazısı (Banner'ın içine entegre gibi)
    try:
        logo = pyfiglet.figlet_format("  CHEF  A.I.", font="slant")
        print(Renkler.GREEN + Renkler.BOLD + logo + Renkler.ENDC)
    except:
        print(f"\n{Renkler.GREEN}=== CHEF A.I. ==={Renkler.ENDC}")
    
    print(Renkler.GREY + "══════════════════════════════════════════════════════════════" + Renkler.ENDC)
    print(f"{Renkler.YELLOW}   >>> v1.0 'GRAND OPENING' EDITION - Yetkili Şef Girişi <<<   {Renkler.ENDC}")
    print(Renkler.GREY + "══════════════════════════════════════════════════════════════" + Renkler.ENDC + "\n")

    # Kısa ve net talimatlar
    print(f"{Renkler.CYAN}[*] Normal Komut: {Renkler.ENDC}Direkt yaz ve enter'a bas.")
    print(f"{Renkler.CYAN}[*] AI Sohbeti:   {Renkler.ENDC}Soru işareti ile başla (Örn: ? Bu nedir?)")
    print("-" * 62 + "\n")

def komut_calistir(komut):
    try:
        # Komut satırı görünümünü de güncelledik
        print(f"{Renkler.GREEN}┌──[ 🍳 {Renkler.BOLD}Chef İşbaşında{Renkler.ENDC} {Renkler.GREEN}]{Renkler.ENDC}")
        print(f"{Renkler.GREEN}└─> {Renkler.CYAN}{komut}{Renkler.ENDC}")
        print(f"{Renkler.GREY}[!] Servis hazırlanıyor...{Renkler.ENDC}")
        
        sonuc = subprocess.run(komut, shell=True, capture_output=True, text=True)
        if sonuc.returncode == 0:
            return sonuc.stdout
        else:
            return f"HATA: {sonuc.stderr}"
    except Exception as e:
        return f"Beklenmedik hata: {str(e)}"

def llm_iste(prompt):
    data = {"model": MODEL_ADI, "prompt": prompt, "stream": False}
    try:
        response = requests.post(OLLAMA_API_URL, json=data)
        if response.status_code == 200: return response.json()['response']
        else: return "Hata: Beyin yanıt vermiyor."
    except: return "Hata: Ollama bağlantısı yok. 'ollama serve' çalışıyor mu?"

def analiz_yap(komut, ciktisi):
    print(f"\n{Renkler.YELLOW}⚡ Chef Tarifi İnceliyor... (Analiz){Renkler.ENDC}")
    
    prompt = f"""
    Sen 'Chef' adında profesyonel bir siber güvenlik uzmanısın.
    Aşağıdaki komut çıktısını analiz et.
    KURALLAR: KESİNLİKLE VE SADECE TÜRKÇE CEVAP VER. Teknik kal, kısa ve net ol.
    KOMUT: {komut}
    ÇIKTI: {ciktisi}
    """
    cevap = llm_iste(prompt)
    
    # Rapor kutusunu da güncelledik
    print(f"\n{Renkler.GREEN}╔═══[ 📝 CHEF'İN GÜNLÜĞÜ ]═════════════════════╗{Renkler.ENDC}")
    print(cevap.strip())
    print(f"{Renkler.GREEN}╚══════════════════════════════════════════════╝{Renkler.ENDC}\n")

def sohbet_et(soru):
    print(f"\n{Renkler.CYAN}💬 Chef Düşünüyor...{Renkler.ENDC}")
    prompt = f"""
    Sen 'Chef' adında bir siber güvenlik asistanısın.
    ÖNEMLİ KURAL: CEVABINI SADECE TÜRKÇE OLARAK VER.
    BAĞLAM: Son Komut: {SON_KOMUT} | Son Çıktı: {SON_CIKTI}
    KULLANICI SORUSU: {soru}
    Cevabı Türkçe, samimi ve teknik bir dille ver.
    """
    cevap = llm_iste(prompt)
    print(f"{Renkler.CYAN}>> {cevap.strip()}{Renkler.ENDC}\n")

def ana_dongu():
    global SON_KOMUT, SON_CIKTI
    acilis_animasyonu()

    while True:
        try:
            # Prompt'a küçük bir alev ikonu ekleyelim
            user_input = input(f"{Renkler.RED}🔥{Renkler.ENDC}{Renkler.BOLD}chef@kali{Renkler.ENDC}:{Renkler.BLUE}~#{Renkler.ENDC} ")
            
            if user_input.lower() in ['q', 'exit']:
                print(f"\n{Renkler.RED}[!] Mutfak kapatılıyor. Eline sağlık Şef.{Renkler.ENDC}")
                break
            
            if user_input.lower() == 'clear':
                acilis_animasyonu()
                continue
            
            if not user_input.strip():
                continue

            if user_input.startswith("?"):
                soru = user_input[1:].strip() 
                sohbet_et(soru)
                continue

            ham_cikti = komut_calistir(user_input)
            SON_KOMUT = user_input
            SON_CIKTI = ham_cikti

            print("\n" + Renkler.GREY + "--- SERVİS ÇIKTISI ---" + Renkler.ENDC)
            print(ham_cikti.strip())
            print(Renkler.GREY + "----------------------" + Renkler.ENDC)

            if len(ham_cikti) > 10 and "HATA" not in ham_cikti:
                analiz_yap(user_input, ham_cikti)

        except KeyboardInterrupt:
            print("\nOperasyon iptal edildi.")

if __name__ == "__main__":
    ana_dongu()
