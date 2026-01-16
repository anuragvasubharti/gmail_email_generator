import re

def main():
    # Input and Output file paths
    input_file = r"E:\Project-Sakshi\gmail_email_generator\Filter_Emails_Ending_With_8_Input.txt"
    output_file = r"E:\Project-Sakshi\gmail_email_generator\Filter_Emails_Ending_With8_Output.txt"

    # Regex:
    # Any characters before digits + last digit before @gmail.com is 8
    # Example: sakshi.virha00008@gmail.com
    pattern = re.compile(r"^.+\d*8@gmail\.com$", re.IGNORECASE)

    total = 0
    matched = 0

    try:
        with open(input_file, "r", encoding="utf-8") as reader, open(output_file, "w", encoding="utf-8") as writer:
            for line in reader:
                line = line.strip()
                if not line:
                    continue

                total += 1

                if pattern.match(line):
                    writer.write(line + "\n")
                    matched += 1

        print("✅ DONE")
        print(f"Total emails checked: {total}")
        print(f"Matched emails ending with 8: {matched}")
        print(f"Output written to: {output_file}")

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
