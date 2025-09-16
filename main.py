import os
from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()
def convert_heic_folder_recursive(folder_path, output_format='jpg', delete_original=True):
    """
    Recursively converts all .heic files in folder and subfolders to specified output format.
    """
    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            if filename.lower().endswith('.heic'):
                heic_path = os.path.join(root, filename)
                try:
                    image = Image.open(heic_path)

                    new_filename = os.path.splitext(filename)[0] + '.' + output_format
                    new_path = os.path.join(root, new_filename)

                    image.save(new_path, output_format.upper())
                    print(f"Converted {heic_path} -> {new_path}")
                    
                    if len(delete_original) > 0:
                        os.remove(heic_path)
                        print(f"Deleted original file: {heic_path}")
                        
                except Exception as e:
                    print(f"Failed to convert {heic_path}: {e}")

if __name__ == "__main__":
    folder = input("Enter the folder path containing HEIC files: ")
    format_choice = input("Enter desired output format (jpg/png): ").lower()
    delete_original = input("Delete original? ( leave blank if no )")
    convert_heic_folder_recursive(folder, format_choice, delete_original)
