"""Local research dashboard. Experiments do not depend on this app."""

from __future__ import annotations

import subprocess
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFERENCE_DEADLINE = date(2026, 12, 15)
INTERNAL_DEADLINE = date(2026, 12, 13)


def read_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    return loaded or {}


def write_yaml(path: Path, payload: dict) -> None:
    path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")


def current_phase(milestones: dict, today: date) -> dict:
    for phase in milestones.get("phases", []):
        start = date.fromisoformat(str(phase["start"]))
        end = date.fromisoformat(str(phase["end"]))
        if start <= today <= end:
            return phase
    phases = milestones.get("phases", [])
    if not phases:
        return {"name": "Unscheduled", "id": 0}
    if today < date.fromisoformat(str(phases[0]["start"])):
        return phases[0]
    return phases[-1]


def progress(tasks: list[dict]) -> float:
    if not tasks:
        return 0.0
    done = sum(1 for task in tasks if task.get("status") == "done")
    return done / len(tasks)


def list_run_manifests() -> list[dict]:
    import json

    root = ROOT / "results" / "raw"
    if not root.exists():
        return []
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(root.glob("*/manifest.json"))
    ]


def word_count_tex(path: Path) -> int:
    if not path.exists():
        return 0
    words = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("%") or stripped.startswith("\\"):
            continue
        words += len(stripped.split())
    return words


def overview(tasks: list[dict], milestones: dict) -> None:
    st.header("Evidence-Bound Human Approval for AI Agents in Health Insurance")
    st.caption("An experimental evaluation of synthetic benefit-record corrections.")
    questions = (ROOT / "research" / "research_questions.md").read_text(encoding="utf-8")
    hypotheses = (ROOT / "research" / "hypotheses.md").read_text(encoding="utf-8")
    phase = current_phase(milestones, date.today())
    remaining = (CONFERENCE_DEADLINE - date.today()).days
    column_a, column_b, column_c = st.columns(3)
    column_a.metric("Current phase", phase.get("name", ""))
    column_b.metric("Days to conference deadline", remaining)
    column_c.metric("Task progress", f"{progress(tasks):.0%}")
    st.write(
        f"Internal target: {INTERNAL_DEADLINE.isoformat()}. "
        f"Conference deadline: {CONFERENCE_DEADLINE.isoformat()}."
    )
    st.progress(progress(tasks))
    st.subheader("Research questions")
    st.markdown(questions)
    st.subheader("Hypotheses")
    st.markdown(hypotheses)
    st.info(
        "Hypotheses are untested until you interpret a checked run. This page does not decide them."
    )


def plan_tab(tasks: list[dict], milestones: dict) -> None:
    st.subheader("Milestones")
    st.dataframe(pd.DataFrame(milestones.get("phases", [])), width="stretch")
    edited = []
    for task in tasks:
        with st.expander(f"{task['id']} — {task['title']}"):
            status = st.selectbox(
                "Status",
                ["todo", "in_progress", "done", "blocked"],
                index=["todo", "in_progress", "done", "blocked"].index(task.get("status", "todo")),
                key=f"status-{task['id']}",
            )
            actual = st.number_input(
                "Actual hours",
                min_value=0.0,
                value=float(task.get("actual_hours", 0.0)),
                step=0.1,
                key=f"hours-{task['id']}",
            )
            updated = dict(task)
            updated["status"] = status
            updated["actual_hours"] = actual
            edited.append(updated)
            dependency = task.get("depends_on") or "nothing"
            st.caption(f"Estimate {task['estimated_hours']} h. Depends on {dependency}.")
    if st.button("Save task status"):
        write_yaml(ROOT / "planning" / "tasks.yaml", {"tasks": edited})
        st.success("Saved planning/tasks.yaml.")
    decision = read_yaml(ROOT / "planning" / "go_no_go.yaml")
    choice = st.radio(
        "Go / no-go",
        ["pending", "go", "no-go"],
        index=["pending", "go", "no-go"].index(decision.get("decision", "pending")),
    )
    rationale = st.text_area("Checkpoint rationale", value=decision.get("rationale", ""))
    if st.button("Save checkpoint"):
        write_yaml(
            ROOT / "planning" / "go_no_go.yaml",
            {"decision": choice, "rationale": rationale, "date": date.today().isoformat()},
        )
        st.success("Saved planning/go_no_go.yaml. Nothing was committed.")


def literature_tab() -> None:
    path = ROOT / "research" / "literature_review_matrix.csv"
    frame = pd.read_csv(path)
    st.caption(
        "Verification stays unverified until you compare a row with the original publication."
    )
    edited = st.data_editor(frame, num_rows="dynamic", width="stretch")
    if st.button("Save literature matrix"):
        edited.to_csv(path, index=False)
        st.success("Saved the literature matrix.")
    if not frame.empty and "zotero_reference_key" in frame.columns:
        keys = [key for key in frame["zotero_reference_key"].dropna().astype(str) if key]
        if keys:
            st.write("Zotero citation keys present in the matrix:")
            st.write(", ".join(keys))
        else:
            st.write("No Zotero citation keys yet.")
    else:
        st.write("The matrix has headers only. Add a source after you have read it.")


def design_tab() -> None:
    st.markdown((ROOT / "docs" / "experiment_guide.md").read_text(encoding="utf-8"))
    st.subheader("Configuration editor")
    profiles = ["smoke.yaml", "standard.yaml", "extended.yaml", "ablation.yaml"]
    choice = st.selectbox("Starting file", profiles)
    source = ROOT / "config" / choice
    text = st.text_area("YAML", value=source.read_text(encoding="utf-8"), height=360)
    if st.button("Validate and save as config/local.yaml"):
        try:
            payload = yaml.safe_load(text)
            from eba_research.models import ExperimentConfig

            ExperimentConfig.model_validate(payload)
        except Exception as exc:  # noqa: BLE001 - show the validation error to the researcher
            st.error(str(exc))
        else:
            (ROOT / "config" / "local.yaml").write_text(text, encoding="utf-8")
            st.success(
                "Saved config/local.yaml. Run it with: uv run eba run --config config/local.yaml"
            )


def runner_tab() -> None:
    profile = st.selectbox("Profile", ["smoke", "standard", "extended", "ablation"])
    config_path = ROOT / "config" / f"{profile}.yaml"
    st.code(config_path.read_text(encoding="utf-8"), language="yaml")
    st.warning("Standard and extended runs can take a long time. Smoke is a development run.")
    if st.button("Run experiment"):
        with st.spinner(f"Running {profile}"):
            completed = subprocess.run(
                ["uv", "run", "eba", "run", "--profile", profile],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
        st.code((completed.stdout or "") + (completed.stderr or ""))
        if completed.returncode != 0:
            st.error(f"Run exited {completed.returncode}.")
    manifests = list_run_manifests()
    if not manifests:
        st.write("No runs recorded.")
        return
    st.subheader("Run history")
    st.dataframe(pd.DataFrame(manifests), width="stretch")
    selected = st.selectbox("Inspect", [item["run_id"] for item in manifests])
    manifest = next(item for item in manifests if item["run_id"] == selected)
    st.json(manifest)


def results_tab() -> None:
    manifests = list_run_manifests()
    if not manifests:
        st.write("No experiment results available. Run a profile before interpreting charts.")
        return
    labels = [item["run_id"] for item in manifests]
    left, right = st.columns(2)
    run_a = left.selectbox("Run A", labels, index=len(labels) - 1)
    run_b = right.selectbox("Run B", ["(none)", *labels])
    summary_path = ROOT / "results" / "raw" / run_a / "metrics_summary.csv"
    if summary_path.exists():
        summary = pd.read_csv(summary_path)
        metric = st.selectbox(
            "Metric",
            sorted(summary["metric"].dropna().unique()) if "metric" in summary else [],
        )
        view = summary.loc[summary["metric"] == metric] if metric else summary
        st.dataframe(view, width="stretch")
        st.download_button(
            "Download summary CSV",
            summary.to_csv(index=False),
            file_name=f"{run_a}-metrics_summary.csv",
        )
    figure_dir = ROOT / "results" / "raw" / run_a / "figures"
    images = sorted(figure_dir.glob("*.png")) if figure_dir.exists() else []
    if images:
        for image in images:
            st.image(str(image), caption=image.name)
    else:
        st.write("No generated charts in this run.")
    table_dir = ROOT / "results" / "raw" / run_a / "tables"
    if table_dir.exists():
        for table in sorted(table_dir.glob("*.tex")):
            st.download_button(
                f"Download {table.name}",
                table.read_text(encoding="utf-8"),
                file_name=table.name,
                key=table.name,
            )
    if run_b != "(none)":
        other = ROOT / "results" / "raw" / run_b / "manifest.json"
        st.write("Manifest comparison is the run metadata, not a statistical test.")
        import json

        st.json(
            {
                "run_a": next(item for item in manifests if item["run_id"] == run_a),
                "run_b": json.loads(other.read_text(encoding="utf-8")),
            }
        )


def manuscript_tab() -> None:
    rows = []
    for path in sorted((ROOT / "manuscript" / "sections").glob("*.tex")):
        rows.append({"section": path.name, "approximate_words": word_count_tex(path)})
    paper_words = word_count_tex(ROOT / "manuscript" / "paper.tex")
    rows.append({"section": "paper.tex abstract block", "approximate_words": paper_words})
    st.dataframe(pd.DataFrame(rows), width="stretch")
    st.write(
        "Figure readiness: generate figures, then review the PDF before uncommenting includes."
    )
    matrix = pd.read_csv(ROOT / "research" / "literature_review_matrix.csv")
    if matrix.empty or "verification_status" not in matrix:
        st.write("No references to verify yet.")
    else:
        st.dataframe(matrix, width="stretch")
    st.markdown((ROOT / "research" / "submission_checklist.md").read_text(encoding="utf-8"))


def journal_tab() -> None:
    path = ROOT / "research" / "research_journal.md"
    st.markdown(path.read_text(encoding="utf-8"))
    note = st.text_area("New journal note")
    if st.button("Append note") and note.strip():
        with path.open("a", encoding="utf-8") as handle:
            handle.write(f"\n## {date.today().isoformat()}\n\n{note.strip()}\n")
        st.success("Appended to the research journal.")
    st.subheader("Decision log")
    st.markdown((ROOT / "research" / "decision_log.md").read_text(encoding="utf-8"))


def git_tab() -> None:
    st.caption("This tab only reads Git state. It does not commit or push.")

    def run(args: list[str]) -> str:
        completed = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=False)
        return (completed.stdout or completed.stderr).strip()

    st.write("Branch:", run(["git", "rev-parse", "--abbrev-ref", "HEAD"]))
    st.write("Commit:", run(["git", "rev-parse", "HEAD"]))
    st.write("Remote:", run(["git", "remote", "-v"]) or "(no remote)")
    st.code(run(["git", "status", "--short"]) or "(clean or not a repository)")
    sync_path = ROOT / "planning" / "last_sync.txt"
    if sync_path.exists():
        st.subheader("Last sync script status")
        st.code(sync_path.read_text(encoding="utf-8"))
    else:
        st.write("No synchronization has been recorded by scripts/sync_git.sh.")


def main() -> None:
    st.set_page_config(page_title="EBA research", layout="wide")
    milestones = read_yaml(ROOT / "planning" / "milestones.yaml")
    tasks_doc = read_yaml(ROOT / "planning" / "tasks.yaml")
    tasks = tasks_doc.get("tasks", [])
    tabs = st.tabs(
        [
            "Overview",
            "Research Plan",
            "Literature Review",
            "Experimental Design",
            "Experiment Runner",
            "Results",
            "Manuscript",
            "Research Journal",
            "Git Status",
        ]
    )
    with tabs[0]:
        overview(tasks, milestones)
    with tabs[1]:
        plan_tab(tasks, milestones)
    with tabs[2]:
        literature_tab()
    with tabs[3]:
        design_tab()
    with tabs[4]:
        runner_tab()
    with tabs[5]:
        results_tab()
    with tabs[6]:
        manuscript_tab()
    with tabs[7]:
        journal_tab()
    with tabs[8]:
        git_tab()


main()
