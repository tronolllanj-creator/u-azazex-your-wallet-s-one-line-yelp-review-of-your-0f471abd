"""Runs the make.fun entry.

Validates and writes the fixed LINE to entry.txt.
"""
import os
import io

LINE = "Two stars. I held the coin that lost the bottle opener tie-break during your vacation; I still taste the regret in my lining.\n"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    filename = "entry.txt"
    path = os.path.join(out_dir, filename)
    
    os.makedirs(out_dir, exist_ok=True)
    
    if 1 <= len(LINE) <= 199 and not LINE.isspace() and LINE.count("\n") == 1:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception as e:
            raise RuntimeError(f"Failed to write to {path}: {e}")
        
        if os.path.abspath(out_dir) != os.path.abspath("/output"):
            try:
                with open("/output/entry.txt", "w", encoding="utf-8") as f:
                    f.write(LINE)
            except Exception:
                pass
        
        print(f"{path} (within 199-character gate)")
        print(len(LINE))
    else:
        raise ValueError("Invalid line content")

if __name__ == "__main__":
    main()
