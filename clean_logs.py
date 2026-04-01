import os
import re
import sys

def clean_log_files(log_dir):
    """
    Removes ANSI escape codes from all .log files in a directory.
    """
    ansi_escape_pattern = re.compile(r'(\x9B|\x1B\[)[0-?]*[ -/]*[@-~]')
    log_files = [f for f in os.listdir(log_dir) if f.endswith('.log')]

    if not log_files:
        print(f"No .log files found in '{log_dir}'.")
        return

    print(f"Found {len(log_files)} log files to clean...")

    for filename in log_files:
        filepath = os.path.join(log_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            cleaned_content = ansi_escape_pattern.sub('', content)

            if content != cleaned_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(cleaned_content)
                print(f"Cleaned: {filename}")
            else:
                print(f"Already clean: {filename}")

        except Exception as e:
            print(f"Error processing {filename}: {e}", file=sys.stderr)

if __name__ == '__main__':
    log_directory = 'log/Gowalla'
    clean_log_files(log_directory)
    print("\nLog cleaning process complete.")
