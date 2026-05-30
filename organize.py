from pathlib import Path
import shutil
import argparse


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

            if target_path.exists():
                print(f"跳过: {item.name}，目标文件已存在")
                continue

            print(f"移动: {item.name} -> {extension}/")
            shutil.move(str(item), str(target_path))


def main():
    parser = argparse.ArgumentParser(
        description="按照文件后缀名整理文件夹里的文件"
    )

    parser.add_argument(
        "folder",
        help="要整理的文件夹路径"
    )

    args = parser.parse_args()

    organize_folder(args.folder)


if __name__ == "__main__":
    main()