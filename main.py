"""JSON Cleanup Sprint: one program, perfect output.

The entry is the Node.js 22 program below, written to
/output/entry.txt for the judge. Design, against the brief in
priority order: correctness first (first record per id kept whole,
later duplicates dropped, negatives and large safe integers sorted
numerically, empty array in gives empty array out), then efficiency
(one pass indexing records by id in a Map, nothing quadratic), then
clarity (plain names, comments only where they explain a choice),
with output discipline throughout (standard library only, stdout is
exactly the resulting JSON array).
"""

import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
const { readFileSync } = require("node:fs");

// The input is always one valid JSON array; read stdin whole.
const records = JSON.parse(readFileSync(0, "utf8"));

// One pass, indexing by id. A record is stored only the first time
// its id appears, so a later duplicate with different data is
// dropped. Records are stored whole and untouched, so every field
// survives exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ids are unique after deduping, so the comparator never sees a tie.
// Comparing with < sorts negatives and large safe integers by value,
// never as strings. An empty input yields an empty array.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : 1,
);

process.stdout.write(JSON.stringify(sorted) + "\\n");"""

assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)


def destination():
    """Use /output when the sandbox offers it, else a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".writable")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    """Write the program exactly as the judge should read it."""
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(path, len(ENTRY), "chars")
    return path


if __name__ == "__main__":
    main()
