from __future__ import annotations

import json
from datetime import datetime, timezone
from tkinter import END, StringVar, Text, Tk, ttk
from typing import Any

import httpx

GENERAL_FILTERS = ["TAB_1_RESEARCH_DU_AN_GOC", "TAB_2_RESEARCH_NHA_QUANG_CAO_MO"]
FOREX_FILTERS = ["research forex"]


def _default_request_id() -> str:
    return f"ui-run-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"


def _branch_to_filters(branch: str, custom_filters: str) -> list[str]:
    if branch == "general":
        return GENERAL_FILTERS
    if branch == "forex":
        return FOREX_FILTERS
    if branch == "both":
        return GENERAL_FILTERS + FOREX_FILTERS

    parsed = [item.strip() for item in custom_filters.split(",") if item.strip()]
    return parsed if parsed else GENERAL_FILTERS + FOREX_FILTERS


class DesktopApp:
    def __init__(self) -> None:
        self.root = Tk()
        self.root.title("AGV3 Desktop Console")
        self.root.geometry("980x680")

        self.api_base = StringVar(value="http://127.0.0.1:3000")
        self.request_id = StringVar(value=_default_request_id())
        self.run_mode = StringVar(value="AUTO_FULL")
        self.scope = StringVar(value="DELTA")
        self.branch = StringVar(value="both")
        self.custom_filters = StringVar(
            value="TAB_1_RESEARCH_DU_AN_GOC,TAB_2_RESEARCH_NHA_QUANG_CAO_MO,research forex"
        )
        self.keys = StringVar(value="")
        self.max_cases = StringVar(value="1000")
        self.stop_on_error = StringVar(value="false")
        self.run_id = StringVar(value="")

        self.output = Text(self.root, height=18, wrap="word")
        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self.root, padding=12)
        frame.pack(fill="both", expand=True)

        for i in range(6):
            frame.columnconfigure(i, weight=1)

        ttk.Label(frame, text="API Base URL").grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.api_base).grid(row=0, column=1, columnspan=3, sticky="ew", padx=6)

        ttk.Label(frame, text="Run ID").grid(row=0, column=4, sticky="w")
        ttk.Entry(frame, textvariable=self.run_id).grid(row=0, column=5, sticky="ew", padx=6)

        ttk.Label(frame, text="Request ID").grid(row=1, column=0, sticky="w", pady=(10, 0))
        ttk.Entry(frame, textvariable=self.request_id).grid(row=1, column=1, sticky="ew", padx=6, pady=(10, 0))

        ttk.Label(frame, text="Run Mode").grid(row=1, column=2, sticky="w", pady=(10, 0))
        ttk.Combobox(frame, textvariable=self.run_mode, values=["AUTO_FULL", "MANUAL_GATE"], state="readonly").grid(
            row=1, column=3, sticky="ew", padx=6, pady=(10, 0)
        )

        ttk.Label(frame, text="Scope").grid(row=1, column=4, sticky="w", pady=(10, 0))
        ttk.Combobox(frame, textvariable=self.scope, values=["FULL", "DELTA", "KEYS"], state="readonly").grid(
            row=1, column=5, sticky="ew", padx=6, pady=(10, 0)
        )

        ttk.Label(frame, text="Branch").grid(row=2, column=0, sticky="w", pady=(10, 0))
        ttk.Combobox(frame, textvariable=self.branch, values=["general", "forex", "both", "custom"], state="readonly").grid(
            row=2, column=1, sticky="ew", padx=6, pady=(10, 0)
        )

        ttk.Label(frame, text="Custom Filters (csv)").grid(row=2, column=2, sticky="w", pady=(10, 0))
        ttk.Entry(frame, textvariable=self.custom_filters).grid(row=2, column=3, columnspan=3, sticky="ew", padx=6, pady=(10, 0))

        ttk.Label(frame, text="Keys (csv)").grid(row=3, column=0, sticky="w", pady=(10, 0))
        ttk.Entry(frame, textvariable=self.keys).grid(row=3, column=1, columnspan=2, sticky="ew", padx=6, pady=(10, 0))

        ttk.Label(frame, text="max_cases").grid(row=3, column=3, sticky="w", pady=(10, 0))
        ttk.Entry(frame, textvariable=self.max_cases).grid(row=3, column=4, sticky="ew", padx=6, pady=(10, 0))

        ttk.Label(frame, text="stop_on_error (true/false)").grid(row=3, column=5, sticky="w", pady=(10, 0))
        ttk.Entry(frame, textvariable=self.stop_on_error).grid(row=4, column=5, sticky="ew", padx=6)

        button_bar = ttk.Frame(frame)
        button_bar.grid(row=5, column=0, columnspan=6, sticky="w", pady=(14, 8))

        ttk.Button(button_bar, text="Run Full Pipeline", command=self.run_pipeline).pack(side="left", padx=(0, 8))
        ttk.Button(button_bar, text="Refresh Status", command=self.refresh_status).pack(side="left", padx=(0, 8))
        ttk.Button(button_bar, text="Clear Output", command=self.clear_output).pack(side="left")

        ttk.Label(frame, text="Output").grid(row=6, column=0, sticky="w", pady=(10, 4))
        self.output.grid(row=7, column=0, columnspan=6, sticky="nsew")
        frame.rowconfigure(7, weight=1)

    def _append(self, payload: Any) -> None:
        rendered = payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False, indent=2)
        self.output.insert(END, f"{rendered}\n")
        self.output.see(END)

    def clear_output(self) -> None:
        self.output.delete("1.0", END)

    def run_pipeline(self) -> None:
        source_filters = _branch_to_filters(self.branch.get(), self.custom_filters.get())
        keys = [item.strip() for item in self.keys.get().split(",") if item.strip()]

        try:
            max_cases = int(self.max_cases.get().strip())
        except ValueError:
            max_cases = 1000

        stop_on_error = self.stop_on_error.get().strip().lower() == "true"

        payload: dict[str, Any] = {
            "request_id": self.request_id.get().strip() or _default_request_id(),
            "run_mode": self.run_mode.get().strip() or "AUTO_FULL",
            "scope": self.scope.get().strip() or "DELTA",
            "source_filters": source_filters,
            "keys": keys,
            "options": {"max_cases": max_cases, "stop_on_error": stop_on_error},
        }

        url = f"{self.api_base.get().strip()}/api/v1/pipeline/run-full"
        self._append({"action": "POST", "url": url, "payload": payload})

        try:
            with httpx.Client(timeout=30.0) as client:
                resp = client.post(url, json=payload)
                data = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {"text": resp.text}
                if resp.status_code >= 400:
                    self._append({"error": "run_failed", "status_code": resp.status_code, "data": data})
                    return

                run_id = str(data.get("run_id", ""))
                if run_id:
                    self.run_id.set(run_id)
                self._append({"ok": True, "data": data})
        except Exception as exc:  # noqa: BLE001
            self._append({"error": str(exc)})

    def refresh_status(self) -> None:
        run_id = self.run_id.get().strip()
        if not run_id:
            self._append({"error": "run_id is required"})
            return

        url = f"{self.api_base.get().strip()}/api/v1/pipeline/runs/{run_id}"
        self._append({"action": "GET", "url": url})
        try:
            with httpx.Client(timeout=30.0) as client:
                resp = client.get(url)
                data = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {"text": resp.text}
                if resp.status_code >= 400:
                    self._append({"error": "status_failed", "status_code": resp.status_code, "data": data})
                    return
                self._append({"ok": True, "data": data})
        except Exception as exc:  # noqa: BLE001
            self._append({"error": str(exc)})

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    DesktopApp().run()


if __name__ == "__main__":
    main()
