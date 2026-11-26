#!/usr/bin/env python3
"""
NWERC Simulation Judge Engine & CLI Tool
Emulates the DOMjudge/Kattis judging environment for NWERC 2025.
"""

import os
import sys
import time
import json
import subprocess
import glob
import math
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROBLEMS_DIR = BASE_DIR / "problems"
SOLUTIONS_DIR = BASE_DIR / "solutions"
TEMPLATES_DIR = BASE_DIR / "templates"
SCOREBOARD_FILE = BASE_DIR / "scoreboard.json"
SCOREBOARD_HTML = BASE_DIR / "scoreboard.html"

# ANSI Colors for realistic terminal feedback
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    GRAY = "\033[90m"

def print_banner(text, color=Colors.CYAN):
    print(f"{color}{Colors.BOLD}{'='*65}{Colors.RESET}")
    print(f"{color}{Colors.BOLD}{text.center(65)}{Colors.RESET}")
    print(f"{color}{Colors.BOLD}{'='*65}{Colors.RESET}")

def load_problems_metadata():
    probs = {}
    if not PROBLEMS_DIR.exists():
        return probs
    for pdir in sorted(PROBLEMS_DIR.iterdir()):
        meta_file = pdir / "metadata.json"
        if meta_file.exists():
            with open(meta_file, "r", encoding="utf-8") as f:
                meta = json.load(f)
                probs[meta["label"].upper()] = meta
    return probs

def find_solution_file(letter, explicit_path=None):
    letter = letter.upper()
    if explicit_path:
        p = Path(explicit_path)
        if p.exists():
            return p
        p_base = BASE_DIR / explicit_path
        if p_base.exists():
            return p_base
        p_sol = SOLUTIONS_DIR / explicit_path
        if p_sol.exists():
            return p_sol
        print(f"{Colors.RED}Error: Solution file '{explicit_path}' not found.{Colors.RESET}")
        sys.exit(1)

    candidates = [
        SOLUTIONS_DIR / f"{letter}.py",
        SOLUTIONS_DIR / f"{letter}.cpp",
        SOLUTIONS_DIR / f"{letter.lower()}.py",
        SOLUTIONS_DIR / f"{letter.lower()}.cpp",
        BASE_DIR / f"{letter}.py",
        BASE_DIR / f"{letter}.cpp",
    ]
    for c in candidates:
        if c.exists():
            return c

    print(f"{Colors.YELLOW}No solution file found for Problem {letter}.{Colors.RESET}")
    print(f"Looked in: {SOLUTIONS_DIR / f'{letter}.py'} (or .cpp)")
    print(f"You can create one quickly using: {Colors.CYAN}nwerc new {letter}{Colors.RESET}")
    sys.exit(1)

def compile_source(src_path):
    suffix = src_path.suffix.lower()
    if suffix == ".py":
        return ["python", str(src_path)], None
    elif suffix in [".cpp", ".cc", ".cxx"]:
        exe_path = src_path.with_suffix(".exe")
        print(f"{Colors.GRAY}Compiling {src_path.name} with g++ -O3 -std=c++20...{Colors.RESET}")
        t0 = time.perf_counter()
        res = subprocess.run(
            ["g++", "-O3", "-std=c++20", str(src_path), "-o", str(exe_path)],
            capture_output=True,
            text=True
        )
        t_compile = time.perf_counter() - t0
        if res.returncode != 0:
            print(f"{Colors.RED}{Colors.BOLD}[COMPILATION ERROR]{Colors.RESET}")
            print(res.stderr)
            sys.exit(1)
        print(f"{Colors.GREEN}Compiled in {t_compile:.2f}s.{Colors.RESET}")
        return [str(exe_path)], exe_path
    elif suffix == ".java":
        print(f"{Colors.GRAY}Compiling Java {src_path.name}...{Colors.RESET}")
        res = subprocess.run(["javac", str(src_path)], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"{Colors.RED}{Colors.BOLD}[COMPILATION ERROR]{Colors.RESET}")
            print(res.stderr)
            sys.exit(1)
        return ["java", "-cp", str(src_path.parent), src_path.stem], None
    else:
        print(f"{Colors.RED}Unsupported file extension: {suffix}{Colors.RESET}")
        sys.exit(1)

def compare_float_tokens(team_out, expected_out, tol=1e-6):
    team_tokens = team_out.strip().split()
    exp_tokens = expected_out.strip().split()
    if len(team_tokens) != len(exp_tokens):
        return False, f"Token count mismatch: expected {len(exp_tokens)}, got {len(team_tokens)}"
    for t_tok, e_tok in zip(team_tokens, exp_tokens):
        try:
            t_val = float(t_tok)
            e_val = float(e_tok)
            diff = abs(t_val - e_val)
            if diff > tol and diff / max(1.0, abs(e_val)) > tol:
                return False, f"Float mismatch: got {t_tok}, expected {e_tok} (diff: {diff:.2e})"
        except ValueError:
            if t_tok != e_tok:
                return False, f"Token mismatch: got '{t_tok}', expected '{e_tok}'"
    return True, "OK"

def compare_standard_tokens(team_out, expected_out):
    team_tokens = team_out.strip().split()
    exp_tokens = expected_out.strip().split()
    if team_tokens == exp_tokens:
        return True, "OK"
    return False, f"Expected {len(exp_tokens)} tokens, got {len(team_tokens)}"

def validate_output(prob_dir, in_file, ans_file, team_output, is_float=False):
    val_exe = prob_dir / "validator.exe"
    if val_exe.exists():
        feedback_dir = BASE_DIR / ".feedback"
        feedback_dir.mkdir(exist_ok=True)
        try:
            res = subprocess.run(
                [str(val_exe), str(in_file), str(ans_file), str(feedback_dir)],
                input=team_output,
                capture_output=True,
                text=True,
                timeout=5
            )
            # Exit code 42 is accepted in Kattis/DOMjudge standard
            if res.returncode in (42, 0):
                return True, "Accepted by validator"
            else:
                err_msg = res.stderr.strip() or res.stdout.strip() or "Validator reported Wrong Answer"
                return False, err_msg
        except Exception as e:
            return False, f"Validator error: {e}"
    elif is_float:
        with open(ans_file, "r", encoding="utf-8") as f:
            expected = f.read()
        return compare_float_tokens(team_output, expected, tol=1e-6)
    else:
        with open(ans_file, "r", encoding="utf-8") as f:
            expected = f.read()
        return compare_standard_tokens(team_output, expected)

def run_single_test(run_cmd, in_file, time_limit):
    with open(in_file, "r", encoding="utf-8") as f_in:
        t0 = time.perf_counter()
        try:
            proc = subprocess.run(
                run_cmd,
                stdin=f_in,
                capture_output=True,
                text=True,
                timeout=time_limit
            )
            elapsed = time.perf_counter() - t0
            if proc.returncode != 0:
                return "RTE", elapsed, proc.stdout, proc.stderr
            return "OK", elapsed, proc.stdout, proc.stderr
        except subprocess.TimeoutExpired:
            return "TLE", time_limit, "", "Time Limit Exceeded"
        except Exception as e:
            return "RTE", 0.0, "", str(e)

def run_tests(letter, solution_path, is_submission=False):
    letter = letter.upper()
    probs = load_problems_metadata()
    if letter not in probs:
        print(f"{Colors.RED}Problem {letter} not recognized.{Colors.RESET}")
        return

    meta = probs[letter]
    prob_dir = PROBLEMS_DIR / letter
    time_limit = meta["time_limit"]
    is_float = (letter == "E")

    sol_file = find_solution_file(letter, solution_path)
    print_banner(f"NWERC 2025 - Problem {letter}: {meta['name']}")
    print(f"Solution:   {Colors.CYAN}{sol_file.name}{Colors.RESET}")
    print(f"Time Limit: {Colors.YELLOW}{time_limit}s{Colors.RESET} | Balloon: {meta['color']}")
    print(f"Mode:       {'JUDGE SUBMISSION (All Tests)' if is_submission else 'SAMPLE TESTING'}")
    print("-" * 65)

    run_cmd, cleanup_exe = compile_source(sol_file)

    test_files = []
    if not is_submission:
        sample_dir = prob_dir / "data" / "sample"
        for inf in sorted(sample_dir.glob("*.in")):
            ansf = inf.with_suffix(".ans")
            if ansf.exists():
                test_files.append((inf, ansf, "sample"))
    else:
        # Full judge suite: sample + secret
        for category in ["sample", "secret"]:
            tdir = prob_dir / "data" / category
            if tdir.exists():
                for inf in sorted(tdir.glob("*.in")):
                    ansf = inf.with_suffix(".ans")
                    if ansf.exists():
                        test_files.append((inf, ansf, category))

    if not test_files:
        print(f"{Colors.RED}No test cases found in {prob_dir}.{Colors.RESET}")
        return

    total_tests = len(test_files)
    passed_tests = 0
    max_time = 0.0
    first_failure = None

    for idx, (in_file, ans_file, category) in enumerate(test_files, 1):
        test_name = f"{in_file.stem} ({category})"
        status, elapsed, team_out, team_err = run_single_test(run_cmd, in_file, time_limit)
        max_time = max(max_time, elapsed)

        if status == "TLE":
            print(f"  [{idx:02d}/{total_tests:02d}] {test_name:<25} {Colors.YELLOW}{Colors.BOLD}TIMELIMIT (> {time_limit:.2f}s){Colors.RESET}")
            first_failure = ("TLE", test_name, in_file, ans_file, "", team_err)
            if is_submission:
                break
            continue
        elif status == "RTE":
            print(f"  [{idx:02d}/{total_tests:02d}] {test_name:<25} {Colors.MAGENTA}{Colors.BOLD}RUN-ERROR ({elapsed:.2f}s){Colors.RESET}")
            first_failure = ("RTE", test_name, in_file, ans_file, "", team_err)
            if is_submission:
                break
            continue

        # Validate correctness
        ok, reason = validate_output(prob_dir, in_file, ans_file, team_out, is_float=is_float)
        if ok:
            passed_tests += 1
            print(f"  [{idx:02d}/{total_tests:02d}] {test_name:<25} {Colors.GREEN}{Colors.BOLD}CORRECT ({elapsed:.3f}s){Colors.RESET}")
        else:
            print(f"  [{idx:02d}/{total_tests:02d}] {test_name:<25} {Colors.RED}{Colors.BOLD}WRONG-ANSWER ({elapsed:.3f}s){Colors.RESET}")
            if not first_failure:
                first_failure = ("WA", test_name, in_file, ans_file, team_out, reason)
            if is_submission:
                break

    print("-" * 65)
    if passed_tests == total_tests:
        print(f"{Colors.GREEN}{Colors.BOLD}[AC / CORRECT] All {total_tests} test cases passed! Max time: {max_time:.3f}s{Colors.RESET}")
        if is_submission:
            print(f"{Colors.GREEN}Awarded {meta['name']} balloon: {meta['color']}! 🎈{Colors.RESET}")
            record_submission(letter, solved=True, attempts=1)
    else:
        verdict, t_name, in_f, ans_f, got_out, reason = first_failure
        print(f"{Colors.RED}{Colors.BOLD}[VERDICT: {verdict}] Failed on {t_name}{Colors.RESET}")
        if not is_submission and verdict == "WA":
            # Print sample diff
            with open(in_f, "r", encoding="utf-8") as f:
                in_preview = f.read().strip()
                if len(in_preview) > 200: in_preview = in_preview[:200] + "... [truncated]"
            with open(ans_f, "r", encoding="utf-8") as f:
                ans_preview = f.read().strip()
                if len(ans_preview) > 200: ans_preview = ans_preview[:200] + "... [truncated]"
            got_preview = got_out.strip()
            if len(got_preview) > 200: got_preview = got_preview[:200] + "... [truncated]"

            print(f"\n{Colors.BOLD}Input:{Colors.RESET}\n{in_preview}")
            print(f"\n{Colors.BOLD}Expected Output:{Colors.RESET}\n{ans_preview}")
            print(f"\n{Colors.BOLD}Your Output:{Colors.RESET}\n{got_preview}")
            print(f"\n{Colors.YELLOW}Feedback: {reason}{Colors.RESET}")
        elif verdict == "RTE":
            print(f"\n{Colors.RED}Runtime Error Traceback:{Colors.RESET}\n{reason}")
        if is_submission:
            record_submission(letter, solved=False, attempts=1)

    print("=" * 65)

def record_submission(letter, solved, attempts=1):
    scoreboard = load_scoreboard()
    team_data = scoreboard.setdefault("teams", {}).setdefault("My Team", {
        "solved_count": 0,
        "total_penalty": 0,
        "problems": {}
    })
    
    prob_rec = team_data["problems"].setdefault(letter, {
        "solved": False,
        "attempts": 0,
        "solve_time_min": 0
    })
    
    if not prob_rec["solved"]:
        prob_rec["attempts"] += attempts
        if solved:
            prob_rec["solved"] = True
            # Calculate time in minutes from contest start or current session
            start_time = scoreboard.get("contest_start_time")
            if not start_time:
                start_time = time.time()
                scoreboard["contest_start_time"] = start_time
            minutes = int((time.time() - start_time) / 60)
            prob_rec["solve_time_min"] = minutes
            team_data["solved_count"] += 1
            # ICPC penalty rule: solve_time + (attempts - 1) * 20
            penalty = minutes + (prob_rec["attempts"] - 1) * 20
            team_data["total_penalty"] += penalty

    save_scoreboard(scoreboard)
    generate_html_scoreboard(scoreboard)

def load_scoreboard():
    if SCOREBOARD_FILE.exists():
        with open(SCOREBOARD_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "contest_name": "NWERC 2025 Simulation",
        "contest_start_time": time.time(),
        "teams": {
            "My Team": {
                "solved_count": 0,
                "total_penalty": 0,
                "problems": {}
            }
        }
    }

def save_scoreboard(data):
    with open(SCOREBOARD_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def print_scoreboard():
    sb = load_scoreboard()
    probs = load_problems_metadata()
    print_banner("NWERC 2025 SCOREBOARD")
    letters = [chr(ord('A') + i) for i in range(12)]
    
    header = f"{'Rank':<5} {'Team':<20} {'Solved':<8} {'Penalty':<8} " + " ".join(f"{l:<3}" for l in letters)
    print(Colors.BOLD + header + Colors.RESET)
    print("-" * len(header))
    
    team_data = sb["teams"].get("My Team", {"solved_count": 0, "total_penalty": 0, "problems": {}})
    solved = team_data["solved_count"]
    pen = team_data["total_penalty"]
    
    prob_cols = []
    for l in letters:
        p_info = team_data["problems"].get(l, {"solved": False, "attempts": 0})
        if p_info["solved"]:
            prob_cols.append(f"{Colors.GREEN}+{p_info['attempts']}{Colors.RESET}")
        elif p_info["attempts"] > 0:
            prob_cols.append(f"{Colors.RED}-{p_info['attempts']}{Colors.RESET}")
        else:
            prob_cols.append(f"{Colors.GRAY}.  {Colors.RESET}")
            
    row = f"{'1':<5} {'My Team':<20} {solved:<8} {pen:<8} " + " ".join(f"{col:<12}" for col in prob_cols)
    print(row)
    print("-" * len(header))

def print_status():
    probs = load_problems_metadata()
    sb = load_scoreboard()
    team_data = sb["teams"].get("My Team", {"problems": {}})
    
    print_banner("NWERC 2025 PROBLEM SET STATUS")
    print(f"{'#':<3} {'Problem Name':<25} {'TL':<6} {'Balloon':<10} {'Status':<12}")
    print("-" * 65)
    for l in sorted(probs.keys()):
        p = probs[l]
        p_info = team_data.get("problems", {}).get(l, {"solved": False, "attempts": 0})
        if p_info.get("solved"):
            st = f"{Colors.GREEN}SOLVED (+{p_info['attempts']}){Colors.RESET}"
        elif p_info.get("attempts", 0) > 0:
            st = f"{Colors.RED}TRYING (-{p_info['attempts']}){Colors.RESET}"
        else:
            st = f"{Colors.GRAY}UNSOLVED{Colors.RESET}"
            
        print(f"{l:<3} {p['name']:<25} {p['time_limit']}s   {p['color']:<10} {st}")
    print("=" * 65)

def create_new_solution(letter, lang="py"):
    letter = letter.upper()
    dest = SOLUTIONS_DIR / f"{letter}.{lang}"
    if dest.exists():
        print(f"{Colors.YELLOW}File {dest.name} already exists.{Colors.RESET}")
        return
    template = TEMPLATES_DIR / f"template.{lang}"
    if template.exists():
        import shutil
        shutil.copy(template, dest)
        print(f"{Colors.GREEN}Created new {lang.upper()} solution: {dest}{Colors.RESET}")
    else:
        with open(dest, "w") as f:
            f.write("# NWERC 2025 Solution\n")
        print(f"{Colors.GREEN}Created {dest}{Colors.RESET}")

def generate_html_scoreboard(sb_data):
    probs = load_problems_metadata()
    letters = [chr(ord('A') + i) for i in range(12)]
    team_data = sb_data["teams"].get("My Team", {"solved_count": 0, "total_penalty": 0, "problems": {}})
    
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>NWERC 2025 Live Scoreboard</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background: #1e1e24;
            color: #f0f0f0;
            margin: 0;
            padding: 24px;
        }}
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #333;
            padding-bottom: 16px;
            margin-bottom: 24px;
        }}
        h1 {{ margin: 0; font-size: 26px; color: #4af; }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background: #282830;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0,0,0,0.4);
        }}
        th, td {{
            padding: 12px 14px;
            text-align: center;
            border-bottom: 1px solid #3a3a46;
        }}
        th {{
            background: #1c1c22;
            font-weight: 600;
            color: #bbb;
        }}
        th.team-col, td.team-col {{ text-align: left; }}
        .balloon {{
            display: inline-block;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 4px;
            vertical-align: middle;
        }}
        .cell-solved {{
            background: #1b4d2e !important;
            color: #4ade80;
            font-weight: bold;
        }}
        .cell-failed {{
            background: #4d1b1b !important;
            color: #f87171;
        }}
        .cell-empty {{
            color: #555;
        }}
    </style>
</head>
<body>
    <div class="header">
        <div>
            <h1>ICPC NWERC 2025 Standings</h1>
            <p style="color: #888; margin: 4px 0 0 0;">Official Simulation Environment &bull; DOMjudge Replica</p>
        </div>
    </div>
    <table>
        <thead>
            <tr>
                <th style="width: 50px;">Rank</th>
                <th class="team-col">Team</th>
                <th style="width: 70px;">Solved</th>
                <th style="width: 80px;">Time</th>
"""
    for l in letters:
        meta = probs.get(l, {"color": "#888", "name": l})
        html += f'<th><span class="balloon" style="background: {meta["color"]};"></span>{l}</th>\n'
    
    html += """</tr>
        </thead>
        <tbody>
            <tr>
                <td>1</td>
                <td class="team-col"><strong>My Team</strong></td>
                <td><strong>""" + str(team_data.get("solved_count", 0)) + """</strong></td>
                <td>""" + str(team_data.get("total_penalty", 0)) + """</td>
"""
    for l in letters:
        p_info = team_data.get("problems", {}).get(l, {"solved": False, "attempts": 0, "solve_time_min": 0})
        if p_info.get("solved"):
            html += f'<td class="cell-solved">+{p_info["attempts"]}<br><small style="font-weight:normal;color:#a3e635">{p_info["solve_time_min"]}m</small></td>\n'
        elif p_info.get("attempts", 0) > 0:
            html += f'<td class="cell-failed">-{p_info["attempts"]}</td>\n'
        else:
            html += '<td class="cell-empty">&bull;</td>\n'
            
    html += """</tr>
        </tbody>
    </table>
</body>
</html>"""
    with open(SCOREBOARD_HTML, "w", encoding="utf-8") as f:
        f.write(html)

def main():
    if len(sys.argv) < 2:
        print_banner("NWERC 2025 SIMULATOR")
        print("Usage:")
        print("  python nwerc.py test <letter> [solution_file]    # Test solution against samples")
        print("  python nwerc.py submit <letter> [solution_file]  # Judge submission (all tests)")
        print("  python nwerc.py new <letter> [py|cpp]            # Scaffold starter template")
        print("  python nwerc.py status                           # Problem set status & info")
        print("  python nwerc.py scoreboard                       # Terminal scoreboard")
        print("  python nwerc.py web                              # Open HTML scoreboard in browser")
        return

    cmd = sys.argv[1].lower()
    if cmd in ["test", "t"]:
        letter = sys.argv[2] if len(sys.argv) > 2 else "A"
        sol = sys.argv[3] if len(sys.argv) > 3 else None
        run_tests(letter, sol, is_submission=False)
    elif cmd in ["submit", "sub", "s"]:
        letter = sys.argv[2] if len(sys.argv) > 2 else "A"
        sol = sys.argv[3] if len(sys.argv) > 3 else None
        run_tests(letter, sol, is_submission=True)
    elif cmd in ["new", "create", "init"]:
        letter = sys.argv[2] if len(sys.argv) > 2 else "A"
        lang = sys.argv[3] if len(sys.argv) > 3 else "py"
        create_new_solution(letter, lang)
    elif cmd in ["status", "info"]:
        print_status()
    elif cmd in ["scoreboard", "sb"]:
        print_scoreboard()
    elif cmd in ["web", "open"]:
        sb = load_scoreboard()
        generate_html_scoreboard(sb)
        webbrowser.open(str(SCOREBOARD_HTML))
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()
