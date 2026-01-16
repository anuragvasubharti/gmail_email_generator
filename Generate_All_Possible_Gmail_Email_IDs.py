import os
import time
from itertools import product

DOMAIN = "@gmail.com"
MIN_DIGITS = 0
MAX_DIGITS = 5

OUTPUT_DIR = "output_id"

BASE_NAMES = [
    # "hello.world",
    # "hello.world.",
    # "hello.world.cloud",
    # "hello.world.cloud.",
    # "hello.world.devops",
    # "hello.world.devops.",
    # "hello.worldcloud",
    # "hello.worldcloud.",
    # "hello.worlddevops",
    # "hello.worlddevops.",
    # "helloworld",
    # "helloworld.",
    # "helloworld.cloud",
    # "helloworld.cloud.",
    # "helloworld.devops",
    # "helloworld.devops.",
    # "helloworldcloud",
    # "helloworldcloud.",
    # "helloworlddevops",
    # "helloworlddevops.",
    # "sakshi",
    # "sakshi.",
     "sakshi.virha",
     "sakshi.virha.",
    # "sakshi.virha.cloud",
    # "sakshi.virha.cloud.",
    # "sakshi.virha.devops",
    # "sakshi.virha.devops.",
    # "sakshi.virhacloud",
    # "sakshi.virhacloud.",
    # "sakshi.virhadevops",
    # "sakshi.virhadevops.",
     "sakshivirha",
     "sakshivirha.",
    # "sakshivirha.cloud",
    # "sakshivirha.cloud.",
    # "sakshivirha.devops",
    # "sakshivirha.devops.",
    # "sakshivirhacloud",
    # "sakshivirhacloud.",
    # "sakshivirhadevops",
    # "sakshivirhadevops.",
    # "virha",
    # "virha.",
    # "virha.sakshi",
    # "virha.sakshi.",
    # "virha.sakshi.cloud",
    # "virha.sakshi.cloud.",
    # "virha.sakshi.devops",
    # "virha.sakshi.devops.",
    # "virha.sakshicloud",
    # "virha.sakshicloud.",
    # "virhasakshi",
    # "virhasakshi.",
    # "virhasakshi.cloud",
    # "virhasakshi.cloud.",
    # "virhasakshi.devops",
    # "virhasakshi.devops.",
    # "virhasakshicloud",
    # "virhasakshicloud.",
    # "virhasakshidevops",
    # "virhasakshidevops.",
]


def safe_folder_name(base: str) -> str:
    """
    Make safe folder name for output.
    sakshi.virha. -> sakshi_dot_virha_dot
    hello.world   -> hello_dot_world
    """
    name = base
    ends_with_dot = name.endswith(".")

    if ends_with_dot:
        name = name[:-1]

    name = name.replace(".", "_dot_")

    if ends_with_dot:
        name += "_dot"

    return name


def generate_suffixes_of_length(length: int):
    """Generate numeric suffixes of exact given length."""
    if length == 0:
        yield ""
        return
    for digits in product("0123456789", repeat=length):
        yield "".join(digits)


def main():
    start_time = time.time()
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    grand_total = 0
    base_summary = []  # list of dict rows for final summary

    print("\n=========== GENERATION STARTED (ALL POSSIBLE) ===========\n")

    for base in BASE_NAMES:
        folder_name = safe_folder_name(base)
        base_output_dir = os.path.join(OUTPUT_DIR, folder_name)
        os.makedirs(base_output_dir, exist_ok=True)

        print(f"📂 Base: '{base}' -> Folder: {base_output_dir}")

        base_total = 0
        file_details = []

        for digit_len in range(MIN_DIGITS, MAX_DIGITS + 1):
            out_file = os.path.join(base_output_dir, f"{folder_name}_{digit_len}digits.txt")

            count = 0
            with open(out_file, "w", encoding="utf-8") as f:
                for suffix in generate_suffixes_of_length(digit_len):
                    f.write(f"{base}{suffix}{DOMAIN}\n")
                    count += 1

            file_details.append((digit_len, out_file, count))
            base_total += count
            grand_total += count

            print(f"   ✅ {digit_len} digits -> {os.path.basename(out_file)} | count = {count}")

        print(f"   🎯 TOTAL for '{base}' = {base_total}\n")

        base_summary.append({
            "base": base,
            "folder": base_output_dir,
            "total": base_total,
            "files": file_details
        })

    # ================= SUMMARY =================
    elapsed = time.time() - start_time

    print("\n===================== FINAL SUMMARY =====================")
    print(f"📂 Output root folder: {OUTPUT_DIR}")
    print(f"⏱️ Time taken: {elapsed:.2f} sec")
    print(f"🎯 GRAND TOTAL EMAIL IDs = {grand_total}")
    print("=========================================================")

    # Top 10 (biggest) bases
    print("\n📌 Base totals (Top 10 by count):")
    base_sorted = sorted(base_summary, key=lambda x: x["total"], reverse=True)
    for i, row in enumerate(base_sorted[:10], start=1):
        print(f"{i:02d}. {row['base']:<25} -> {row['total']}")

    print("\n✅ PROGRAM EXITING NOW.\n")


if __name__ == "__main__":
    main()
