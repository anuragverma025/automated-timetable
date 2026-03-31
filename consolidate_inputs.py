import os
import glob
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "inputs")


def _merge_files(pattern, output_file, key_cols=None):
    paths = sorted(glob.glob(os.path.join(INPUT_DIR, pattern)))
    if not paths:
        print(f"No files found for pattern {pattern}, skipping {output_file}")
        return

    print(f"Merging {len(paths)} files into {output_file}:")
    frames = []
    for p in paths:
        print(f"  - {os.path.basename(p)}")
        try:
            df = pd.read_csv(p)
        except Exception as e:
            print(f"    WARNING: failed to read {p}: {e}")
            continue
        frames.append(df)

    if not frames:
        print(f"No valid frames read for {output_file}")
        return

    merged = pd.concat(frames, ignore_index=True)

    if key_cols:
        merged = merged.drop_duplicates(subset=key_cols, keep='first')
    else:
        merged = merged.drop_duplicates(keep='first')

    out_path = os.path.join(INPUT_DIR, output_file)
    merged.to_csv(out_path, index=False)
    print(f"Wrote {out_path} ({len(merged)} rows)")


def consolidate():
    os.makedirs(INPUT_DIR, exist_ok=True)

    _merge_files('combined*.csv', 'combined.csv', key_cols=None)
    _merge_files('elective*.csv', 'elective.csv', key_cols=None)
    _merge_files('rooms*.csv', 'rooms.csv', key_cols=None)

    # Remove all non-canonical CSVs to enforce the three-file policy
    canonical = {'combined.csv', 'elective.csv', 'rooms.csv'}
    for path in glob.glob(os.path.join(INPUT_DIR, '*.csv')):
        filename = os.path.basename(path)
        if filename not in canonical:
            try:
                os.remove(path)
                print(f"Removed legacy input file: {filename}")
            except Exception as e:
                print(f"Could not remove legacy file {filename}: {e}")

    print("Consolidation complete. Only canonical files remain in inputs/.")


if __name__ == '__main__':
    consolidate()
