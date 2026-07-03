import os

# getting files dir and other configs
DIRECTORY = r"C:/Users/hp/desktop/tech_rise_asswk3/bulkimages/"   # r means raw text for dir # Change to your folder path
PREFIX = "alv"  # Prefix for new names
START_NUMBER = 0  # Starting number
PADDING = 7  # Number of digits (3 = 001, 4 = 0001)
# ++++++++++++++++++++++++++++++++++++

# Supported image formats
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.ico'}

def rename_images():
    # Get all image files
    images = []
    for file in os.listdir(DIRECTORY):
        ext = os.path.splitext(file)[1].lower()
        if ext in IMAGE_EXTENSIONS:
            
            images.append(file)
    
    images.sort()  # Sort alphabetically
    
    if not images:
        print("No images found in directory!")
        return
    
    print(f"Found {len(images)} images\n")
    
    # Rename each image
    for i, old_name in enumerate(images, start=START_NUMBER):
        ext = os.path.splitext(old_name)[1].upper()
        new_name = f"{PREFIX}_{i:0{PADDING}d}{ext}"
        
        old_path = os.path.join(DIRECTORY, old_name)
        new_path = os.path.join(DIRECTORY, new_name)
        
        os.rename(old_path, new_path)
        print(f"✓ {old_name} → {new_name}")
    
    print(f"\n Successfully renamed {len(images)} images!")

# Run the script
if __name__ == "__main__":
    rename_images()