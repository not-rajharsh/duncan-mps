from pathlib import Path
import tarfile

def extract_package(archive_path, dest_dir):
    safe_members = []
    archive_path = Path(archive_path)
    dest = Path(dest_dir)

    if archive_path.name.endswith(".tar.gz"):
        with tarfile.open(archive_path, mode='r') as tar:
            members = tar.getmembers()

            if len(members) > 5000:
                raise ValueError("Too many files")

            total = 0
            for m in members:
                target = (dest / m.name).resolve()
                if not target.is_relative_to(dest.resolve()):
                    raise ValueError(f"Unsafe path: {m.name}")

                total += m.size
                if total > 200_000_000:
                    raise ValueError("Archive too large")
                if m.issym() or m.islnk():
                    raise ValueError("Symlinks and hard links not allowed")
                
                safe_members.append(m)

            tar.extractall(dest_dir, members=safe_members, filter="data")
            return [dest / m.name for m in safe_members if m.isfile()]
    
    elif archive_path.name.endswith((".whl", ".zip")):
        raise NotImplementedError("Zip support comes next")
    else:
        raise ValueError("Unsupported file type") 


if __name__ == "__main__":
    files = extract_package("downloads\\requests-2.32.3.tar.gz", "extracted/requests-2.32.3")
    print(len(files), "files extracted")