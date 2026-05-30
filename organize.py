from pathlib import Path
import shutil


def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        print(f"文件夹不存在: {folder}")
        return

    if not folder.is_dir():
        print(f"这不是一个文件夹: {folder}")
        return

    for item in folder.iterdir():
        if item.is_file():
            extension = item.suffix.lower().replace(".", "")

            if extension == "":
                extension = "no_extension"

            target_folder = folder / extension
            target_folder.mkdir(exist_ok=True)

            target_path = target_folder / item.name

            print(f"移动: {item.name} -> {extension}/")
            shutil.move(str(item), str(target_path))


organize_folder("test-files")