import subprocess
import time
import requests
import os

# Step 1: Run app.py
print("🚀 Starting Flask app...")
app_process = subprocess.Popen(
    ["python", "app.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Wait for server to start
time.sleep(3)

# Step 2: Run ngrok
print("🌐 Starting ngrok...")
ngrok_process = subprocess.Popen(
    ["ngrok", "http", "5000"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.STDOUT
)

# Wait for ngrok to initialize
time.sleep(3)

# Step 3: Fetch public URL from ngrok API
try:
    response = requests.get("http://127.0.0.1:4040/api/tunnels")
    print("response" , response)
    print()
    print()
    print()
    data = response.json()
    print("data,", data)
    print()
    print()

    public_url = None

    for tunnel in data['tunnels']:
        print("tunnel, ", tunnel)
        print()
        if "https" in tunnel['public_url']:
            public_url = tunnel['public_url']
            break

    if public_url:
        print("\n✅ Your Public URL:")
        print(public_url)
    else:
        print("❌ No HTTPS tunnel found.")

except Exception as e:
    print("❌ Error fetching ngrok URL:", e)

# Keep script running
try:
    app_process.wait()
except KeyboardInterrupt:
    print("\n🛑 Shutting down...")
    app_process.terminate()
    ngrok_process.terminate()