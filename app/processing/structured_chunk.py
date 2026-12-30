import re


def is_heading(line):
    """
    Identify likely document headings.
    """

    line = line.strip()

    if not line:
        return False

    # Section headings, e.g. Section 5: Learning
    if re.match(r"^Section\s+\d+\s*:", line, re.IGNORECASE):
        return True

    # Common policy headings
    known_headings = {
        "refund window",
        "conditions",
        "processing",
        "document control",
        "entitlement",
        "carry forward",
        "employment type",
        "daily limits by grade",
    }

    if line.lower() in known_headings:
        return True

    return False


def is_table_header(line):
    """
    Detect common table header rows.
    """

    line = line.lower()

    return (
        "grade and city tier" in line
        or (
            "employment type" in line
            and "earned" in line
            and "casual" in line
        )
    )


def reconstruct_leave_table(lines):
    """
    Reconstruct the vertically extracted Leave Policy table
    into complete rows.
    """

    reconstructed = []

    i = 0

    while i < len(lines):

        if lines[i].lower() == "employment type":

            # Preserve the table heading.
            reconstructed.append(
                "Employment type | Earned | Casual | Sick"
            )

            i += 4

            # Each employee category is followed by
            # three numeric values.
            while i + 3 < len(lines):

                employee_type = lines[i]

                if employee_type.lower() in {
                    "entitlement",
                    "carry forward"
                }:
                    break

                values = lines[i + 1:i + 4]

                if not all(value.isdigit() for value in values):
                    break

                row = (
                    f"{employee_type} | "
                    f"{values[0]} | "
                    f"{values[1]} | "
                    f"{values[2]}"
                )

                reconstructed.append(row)

                i += 4

            continue

        reconstructed.append(lines[i])
        i += 1

    return reconstructed

def chunk_structured_text(
    text,
    chunk_size=1000,
    metadata=None
):
    """
    Experimental line-aware chunking.

    - Preserves complete lines.
    - Keeps headings with their content.
    - Preserves table rows.
    - Repeats table headers when a table spans chunks.
    - Allows chunks to exceed chunk_size when necessary
      to avoid splitting a line.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if not text or not text.strip():
        return []

    metadata = metadata or {}

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]
    # Reconstruct the vertically extracted leave table.
    lines = reconstruct_leave_table(lines)

    chunks = []
    current_lines = []
    current_length = 0
    table_header = None
    chunk_index = 0

    def save_chunk():
        nonlocal current_lines, current_length, chunk_index

        if not current_lines:
            return

        chunks.append({
            **metadata,
            "chunk_index": chunk_index,
            "text": "\n".join(current_lines)
        })

        chunk_index += 1
        current_lines = []
        current_length = 0

    for line in lines:

        # Track table headers.
        if is_table_header(line):
            table_header = line

        # Preserve the table header when starting
        # a new chunk in the middle of a table.
        is_table_row = (
            table_header is not None
            and line != table_header
            and bool(re.search(r"\d", line))
        )

        addition = len(line) + 1

        if current_length + addition > chunk_size:

            # Save the current chunk before adding
            # the next complete line.
            save_chunk()

            # Repeat the table header if necessary.
            if is_table_row:
                current_lines.append(table_header)
                current_length = len(table_header) + 1

        current_lines.append(line)
        current_length += addition

        # Reset table tracking when another heading
        # indicates that the table section has ended.
        if is_heading(line) and table_header is not None:
            if line.lower() not in {
                "daily limits by grade",
                "employment type"
            }:
                table_header = None

    save_chunk()

    return chunks
