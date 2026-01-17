import os
import time
import shutil
import random
import string

DOCUMENTS_PATH = os.path.expanduser("C:/Users/lakah/OneDrive/Documents/test_file")
os.makedirs(DOCUMENTS_PATH, exist_ok=True)

def simulate_ransomware_effect():
    print("🛑 Simulating ransomware effect (FAKE + SAFE)...")

    files = [f for f in os.listdir(DOCUMENTS_PATH) if f.endswith('.txt')]
    if not files:
        print("❌ No .txt files to encrypt. Create some first!")
        return

    for file in files:
        path = os.path.join(DOCUMENTS_PATH, file)

        # Read original data in  bytes
        with open(path, 'rb') as f:
            data = f.read()

        # Fake encrypt (randomize bytes) 
        fake_encrypted = os.urandom(len(data))

        # Write to new encrypted file
        encrypted_path = path + ".locked"
        with open(encrypted_path, 'wb') as f:
            f.write(fake_encrypted)

        # Delete original file
        os.remove(path)

        # Simulate processing delay
        time.sleep(0.1)

        print(f"🔐 Encrypted {file} ➜ {os.path.basename(encrypted_path)}")

    print("✅ Simulation complete. All files replaced with .locked versions.")

# Optional: Preload test files
def create_test_files(n=200):
    for _ in range(n):
        fname = ''.join(random.choices(string.ascii_lowercase, k=6)) + ".txt"
        fpath = os.path.join(DOCUMENTS_PATH, fname)
        with open(fpath, 'w') as f:
            f.write("This is a safe test file.\n" * random.randint(10, 50))
    print(f"📝 Created {n} test files.")

# Use this first time
create_test_files()

# Run simulation
simulate_ransomware_effect()