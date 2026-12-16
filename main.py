# SPDX-License-Identifier: MIT
import os

# Receipt chain, consequence escalation: exact time, amount, purchase and
# balance up front; the account then alerts two external actors and, as the
# final punch word, physics itself.
TEXT = (
    "2:12 a.m. $154 for a trampoline. Balance $6.40. "
    "I've alerted your landlord, your mother, and gravity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
