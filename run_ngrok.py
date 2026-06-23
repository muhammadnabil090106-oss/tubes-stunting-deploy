import subprocess
import time
from pyngrok import ngrok
import sys

print("Menjalankan Streamlit...")
process = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501", "--server.headless", "true"])

time.sleep(5)  # Beri waktu Streamlit untuk jalan

print("Membuat tunnel ngrok...")
try:
    # Membuka tunnel ke port 8501
    public_url = ngrok.connect(8501)
    print(f"\n" + "="*60)
    print(f"Aplikasi Streamlit berhasil dideploy!")
    print(f"URL Publik: {public_url.public_url}")
    print(f"="*60 + "\n")
    print("Mendengarkan... (Biarkan terminal ini terbuka)")
    
    # Tunggu process selesai
    process.wait()
except Exception as e:
    print(f"Error saat menjalankan ngrok: {e}")
    print("\n[NOTE] Jika error karena Authtoken, jalankan perintah ini di terminal terlebih dahulu:")
    print("ngrok config add-authtoken <TOKEN_ANDA>")
    process.kill()
