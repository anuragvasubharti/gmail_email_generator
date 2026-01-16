import os
import time
from itertools import product

DOMAIN = "@gmail.com"
OUTPUT_DIR = "output_21"

TARGET_LOCAL_LENGTH = 21
MIN_DIGITS = 0
MAX_DIGITS = 5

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
    name = base
    ends_with_dot = name.endswith(".")
    if ends_with_dot:
        name = name[:-1]
    name = name.replace(".", "_dot_")
    if ends_with_dot:
        name += "_dot"
    return name


def generate_suffixes_of_length(length: int):
    if length == 0:
        yield ""
        return
    for digits in product("0123456789", repeat=length):
        yield "".join(digits)


def main():
    start_time = time.time()
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    grand_total = 0
    matched_bases = 0
    skipped_too_long = 0
    skipped_digits_outside = 0

    print("\n=========== GENERATION STARTED (LOCAL PART LENGTH = 21) ===========\n")

    for base in BASE_NAMES:
        base_len = len(base)
        required_digits = TARGET_LOCAL_LENGTH - base_len

        # base too long
        if required_digits < 0:
            skipped_too_long += 1
            print(f"❌ SKIP Base too long: '{base}' len={base_len} (> {TARGET_LOCAL_LENGTH})")
            continue

        # required digits outside allowed range
        if not (MIN_DIGITS <= required_digits <= MAX_DIGITS):
            skipped_digits_outside += 1
            print(f"⚠️ SKIP Base: '{base}' len={base_len}, required_digits={required_digits} (allowed {MIN_DIGITS}..{MAX_DIGITS})")
            continue

        folder_name = safe_folder_name(base)
        base_output_dir = os.path.join(OUTPUT_DIR, folder_name)
        os.makedirs(base_output_dir, exist_ok=True)

        out_file = os.path.join(base_output_dir, f"{folder_name}_{required_digits}digits_len21.txt")

        count = 0
        with open(out_file, "w", encoding="utf-8") as f:
            for suffix in generate_suffixes_of_length(required_digits):
                local_part = base + suffix
                if len(local_part) != TARGET_LOCAL_LENGTH:
                    continue
                f.write(f"{local_part}{DOMAIN}\n")
                count += 1

        matched_bases += 1
        grand_total += count

        print(f"📂 Base: '{base}' -> Folder: {base_output_dir}")
        print(f"   ✅ Required digits = {required_digits}")
        print(f"   📄 File: {os.path.basename(out_file)}")
        print(f"   🎯 Count: {count}\n")

    elapsed = time.time() - start_time

    print("\n===================== FINAL SUMMARY =====================")
    print(f"📂 Output root folder: {OUTPUT_DIR}")
    print(f"⏱️ Time taken: {elapsed:.2f} sec")
    print(f"✅ Bases processed: {len(BASE_NAMES)}")
    print(f"✅ Bases generated: {matched_bases}")
    print(f"❌ Skipped (base > 21 chars): {skipped_too_long}")
    print(f"⚠️ Skipped (required digits outside range): {skipped_digits_outside}")
    print(f"🎯 GRAND TOTAL EMAIL IDs GENERATED = {grand_total}")
    print("=========================================================")

    print("\n✅ PROGRAM EXITING NOW.\n")


if __name__ == "__main__":
    main()
