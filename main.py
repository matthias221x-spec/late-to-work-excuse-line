"""late_to_work_excuse_entrypoint for the funniest late excuse bounty."""
import os as late_os_module_alias  # late import os unique marker
from pathlib import Path as LateOutputPath  # late path class alias

LATE_EXCUSE_LINE = "Sorry I'm late — my alarm and I had a meeting about boundaries, and it decided 7 AM was outside its working hours."
LATE_MAX_CHARACTERS = 140  # late gate character ceiling from the bounty rules
LATE_REQUIRED_FRAGMENTS = ("Sorry I'm late", "boundaries", "working hours")  # late fragments
LATE_OUTPUT_FILENAME = "entry.txt"  # late output filename constant
LATE_DEFAULT_OUTPUT_DIR = "/output"  # late fallback output directory
LATE_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # late environment variable name
LATE_ENCODING_NAME = "utf-8"  # late text encoding declaration


def late_validate_excuse_line(late_candidate_text: str) -> str:  # late validator def
    """late_validate_excuse_line checks the excuse before it ships."""
    late_stripped_candidate = late_candidate_text.strip()  # late strip whitespace
    if not late_stripped_candidate:  # late empty guard branch
        raise ValueError("late excuse line must not be empty")  # late empty error
    if len(late_stripped_candidate) > LATE_MAX_CHARACTERS:  # late length ceiling check
        raise ValueError(f"late line {len(late_stripped_candidate)} chars over {LATE_MAX_CHARACTERS}")
    for late_fragment in LATE_REQUIRED_FRAGMENTS:  # late required fragment loop
        if late_fragment not in late_stripped_candidate:  # late fragment missing check
            raise ValueError(f"late missing fragment: {late_fragment}")  # late fragment error
    if "\n" in late_stripped_candidate:  # late exactly one line, no line breaks
        raise ValueError("late excuse must stay on one line")  # late line break error
    return late_stripped_candidate  # late validated line return


def late_resolve_output_dir() -> LateOutputPath:  # late output dir resolver def
    """late_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the late entry."""
    late_raw_env_value = late_os_module_alias.environ.get(LATE_ENV_VAR_NAME, "")  # late env read
    late_chosen_dir_text = late_raw_env_value.strip() or LATE_DEFAULT_OUTPUT_DIR  # late dir pick
    late_resolved_path = LateOutputPath(late_chosen_dir_text)  # late path object build
    return late_resolved_path  # late resolved directory return


def late_write_entry_file(late_final_line: str) -> LateOutputPath:  # late writer def
    """late_write_entry_file writes entry.txt for the late bounty."""
    late_target_dir = late_resolve_output_dir()  # late target directory lookup
    late_target_dir.mkdir(parents=True, exist_ok=True)  # late ensure directory exists
    late_target_file = late_target_dir / LATE_OUTPUT_FILENAME  # late target file join
    late_payload_text = late_final_line + "\n"  # late payload with newline
    late_target_file.write_text(late_payload_text, encoding=LATE_ENCODING_NAME)  # late file write
    return late_target_file  # late written file return


def late_main_entrypoint() -> int:  # late main entrypoint def
    """late_main_entrypoint validates, writes, and echoes the excuse line."""
    late_checked_line = late_validate_excuse_line(LATE_EXCUSE_LINE)  # late validation call
    late_written_path = late_write_entry_file(late_checked_line)  # late write call
    late_readback_text = late_written_path.read_text(encoding=LATE_ENCODING_NAME)  # late readback
    assert late_readback_text.strip() == late_checked_line, "late readback mismatch"  # late assert
    print(late_checked_line)  # late stdout echo of the line
    return 0  # late success exit code


if __name__ == "__main__":  # late direct execution guard
    raise SystemExit(late_main_entrypoint())  # late exit with main result
