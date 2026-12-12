import os

LINE = "My Wi-Fi didn't drop; it dramatically fainted after seeing my 47 open tabs, three downloads, and a video call with my whole extended family."

def main():
    print(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

if __name__ == "__main__":
    main()
