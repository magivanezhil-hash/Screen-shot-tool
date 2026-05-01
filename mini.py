import pyautogui
import time
from datetime import datetime

def take_screenshot():
    print("📸 Screenshot will be taken in 5 seconds...")
    time.sleep(5)
    
    # Take screenshot
    screenshot = pyautogui.screenshot()
    
    # Create filename with timestamp
    filename = datetime.now().strftime("screenshot_%Y-%m-%d_%H-%M-%S.png")
    
    # Save screenshot
    screenshot.save(filename)
    
    print(f"✅ Screenshot saved as {filename}")

def main():
    while True:
        print("\n--- Screenshot Tool ---")
        print("1. Take Screenshot")
        print("2. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            take_screenshot()
        elif choice == "2":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()