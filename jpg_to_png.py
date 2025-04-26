from PIL import Image
import os
import sys

def convert_jpg_to_png(input_folder, output_folder=None):
    """
    Convert all JPG files in the input folder to PNG format
    
    Args:
        input_folder: Folder containing JPG files
        output_folder: Folder to save PNG files (if None, uses input_folder)
    """
    # If no output folder is specified, use the input folder
    if output_folder is None:
        output_folder = input_folder
    
    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")
    
    # Count statistics
    total_files = 0
    converted_files = 0
    skipped_files = 0
    
    # Get all files in the input folder
    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)
        
        # Skip if not a file
        if not os.path.isfile(file_path):
            continue
            
        # Check if it's a JPG file
        lower_filename = filename.lower()
        if lower_filename.endswith('.jpg') or lower_filename.endswith('.jpeg'):
            total_files += 1
            
            # Generate output filename - replace extension with .png
            base_name = os.path.splitext(filename)[0]
            output_filename = f"{base_name}.png"
            output_path = os.path.join(output_folder, output_filename)
            
            # Skip if output file already exists
            if os.path.exists(output_path):
                print(f"Skipping {filename} - output file already exists")
                skipped_files += 1
                continue
                
            try:
                # Open the image
                with Image.open(file_path) as img:
                    # Convert and save as PNG
                    print(f"Converting {filename} to PNG")
                    img.save(output_path, 'PNG')
                    converted_files += 1
                    print(f"Saved as {output_filename}")
            except Exception as e:
                print(f"Error converting {filename}: {e}")
                skipped_files += 1
        
    # Print summary
    print(f"\nConversion complete!")
    print(f"Total JPG files found: {total_files}")
    print(f"Successfully converted: {converted_files}")
    print(f"Skipped or failed: {skipped_files}")

if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1:
        input_folder = sys.argv[1]
        output_folder = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        # Prompt for input if not provided via command line
        input_folder = input("Enter the folder containing JPG files: ")
        output_choice = input("Enter output folder (or press Enter to use the same folder): ")
        output_folder = output_choice if output_choice else None
    
    # Run the conversion
    convert_jpg_to_png(input_folder, output_folder)
