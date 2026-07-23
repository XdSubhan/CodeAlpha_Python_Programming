import os
import shutil

def organize_images():
    print("--- Welcome to CodeAlpha File Automation Script ---")
    
    # Current folder ka path lena
    current_dir = os.getcwd()
    print(f"Current Directory: {current_dir}")
    
    # --- AUTOMATIC TEST FILES (For Demo) ---
    # Agar folder mein koi image nahi hai, toh yeh code khud hi test files bana dega
    test_files = ["sample_image1.jpg", "sample_image2.jpg"]
    created_test_files = False
    
    # Check karna ke kya pehle se koi .jpg file hai?
    existing_jpgs = [f for f in os.listdir(current_dir) if f.lower().endswith('.jpg')]
    
    if not existing_jpgs:
        print("\n[INFO] Folder mein koi image nahi mili. Aapke test ke liye 2 dummy images banayi ja rahi hain...")
        for file_name in test_files:
            # Aik khali test file banana
            with open(file_name, 'w') as f:
                f.write("test image content")
            created_test_files = True
        print("Dummy files 'sample_image1.jpg' aur 'sample_image2.jpg' ban gayi hain!")

    # --- MAIN AUTOMATION LOGIC ---
    # Naya folder banana
    destination_folder = os.path.join(current_dir, "Organized_Images")
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print("\nCreating new folder: 'Organized_Images'...")

    # Files ko scan aur move karna
    files = os.listdir(current_dir)
    moved_count = 0

    for file_name in files:
        # Sirf .jpg files ko move karna, aur 'Organized_Images' folder ko skip karna
        if file_name.lower().endswith('.jpg') and file_name not in test_files:
            source_path = os.path.join(current_dir, file_name)
            destination_path = os.path.join(destination_folder, file_name)
            
            shutil.move(source_path, destination_path)
            print(f"Moved: {file_name} -> Organized_Images/")
            moved_count += 1
            
    # Agar humne test files banayi thin, unhe bhi move karte hain
    if created_test_files:
        for file_name in test_files:
            source_path = os.path.join(current_dir, file_name)
            destination_path = os.path.join(destination_folder, file_name)
            if os.path.exists(source_path):
                shutil.move(source_path, destination_path)
                print(f"Moved (Test File): {file_name} -> Organized_Images/")
                moved_count += 1

    # Final Summary
    print("-" * 50)
    if moved_count > 0:
        print(f"Success! Total {moved_count} images ko successfully move kar diya gaya.")
    else:
        print("Is folder mein abhi bhi koi image nahi mili.")
    print("-" * 50)

if __name__ == "__main__":
    organize_images()