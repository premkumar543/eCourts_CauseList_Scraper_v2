import zipfile, os
def make_zip_from_files(file_paths, output_dir, zip_name='output.zip'):
    zip_path = os.path.join(output_dir, zip_name)
    with zipfile.ZipFile(zip_path, 'w') as z:
        for p in file_paths:
            z.write(p, arcname=os.path.basename(p))
    return zip_path
