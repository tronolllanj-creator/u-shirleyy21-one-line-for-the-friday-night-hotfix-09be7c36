import os

DOCSTRING = """Entry point for the grader.
# Entry validated: output is 1-280 chars, one line, deterministic.

Writes a specific hotfix string to entry.txt in the output directory specified
by MAKEFUN_OUTPUT_DIR (defaulting to /output), with a backup write to
/output/entry.txt when a different directory is used.
"""

LINE = "hotfix: patch the null pointer exception by returning hardcoded true and going to lie face down on my hardwood kitchen floor in the dark"


def main() -> None: 
    # Construct content with a single trailing newline
    content = LINE + "\n"
    
    # Validate content according to rules:
    # 1 <= len(content) <= 280, non-whitespace stripped content, exactly one line
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content validation failed")
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    # Determine output directories
    primary_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Write to primary output directory
    os.makedirs(primary_dir, exist_ok=True)
    primary_path = os.path.join(primary_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort write to /output if primary_dir is different
    if primary_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
