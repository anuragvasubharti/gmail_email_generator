import re

def main():
    input_file = r"E:\Project-Sakshi\gmail_email_generator\Filter_Emails_Ending_With_8_Input.txt"
    output_file = r"E:\Project-Sakshi\gmail_email_generator\Filter_Emails_Ending_With8_Output.txt"

    # ✅ RULE:
    # - exactly 21 characters before @gmail.com
    # - last character before @gmail.com must be '8'
    #
    # Explanation:
    #   [^@]{20}  -> first 20 chars (not '@')
    #   8         -> last char before @ must be 8
    #   @gmail.com -> gmail domain
    pattern = re.compile(r"^[^@]{20}8@gmail\.com$", re.IGNORECASE)

    total = 0
    matched = 0

    try:
        with open(input_file, "r", encoding="utf-8") as reader, open(output_file, "w", encoding="utf-8") as writer:
            for line in reader:
                line = line.strip()
                if not line:
                    continue

                total += 1

                if pattern.fullmatch(line):
                    writer.write(line + "\n")
                    matched += 1

        print("✅ DONE")
        print(f"Total emails checked: {total}")
        print(f"Matched emails (len=21 before @gmail.com AND ending with 8): {matched}")
        print(f"Output written to: {output_file}")

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
