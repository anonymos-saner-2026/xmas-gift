from pathlib import Path

def list_image_paths(directory_path):
    # Create a Path object
    path = Path(directory_path)
    
    # Define common image extensions
    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    
    # Check if directory exists
    if not path.exists():
        print(f"Directory not found: {directory_path}")
        return

    print(f"Listing images in: {directory_path}\n" + "-"*30)

    # Use a list comprehension to grab paths of all images
    image_paths = [
        str(file.resolve()) 
        for file in path.iterdir() 
        if file.suffix.lower() in extensions
    ]

    for p in image_paths:
        print(p)
        
    return image_paths

# Execute
folder = "/home/tungnvt5re/decomytree++/removed"
all_paths = list_image_paths(folder)