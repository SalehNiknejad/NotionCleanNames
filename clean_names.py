import os

base_dir = os.getcwd()

for root, dirs, files in os.walk(base_dir, topdown=False):
    for name in files + dirs:
        full_path = os.path.join(root, name)

        if len(name) > 15 and ' ' in name:
            name_without_ext, ext = os.path.splitext(name)

            parts = name_without_ext.rsplit(' ', 1)
            if len(parts) == 2 and len(parts[1]) > 5:
                new_name = parts[0] + ext
                new_path = os.path.join(root, new_name)

                if not os.path.exists(new_path):
                    os.rename(full_path, new_path)
                    print(f'Renamed: {full_path} -> {new_path}')
                else:
                    print(f'Skip (already exists): {new_path}')
