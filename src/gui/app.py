"""Десктоп-приложение «Графический пароль» (Tkinter)."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from pathlib import Path

from src.gui.pattern_canvas import PatternInputState
from src.services.password_service import PasswordService

GRID = 3
CELL = 72
MARGIN = 40
DOT_R = 10


def _dot_centers() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for i in range(GRID * GRID):
        r, c = divmod(i, GRID)
        x = MARGIN + c * CELL
        y = MARGIN + r * CELL
        out.append((x, y))
    return out


def _hit_test(x: int, y: int, centers: list[tuple[int, int]], radius: int = 28) -> int | None:
    for idx, (cx, cy) in enumerate(centers):
        if (x - cx) ** 2 + (y - cy) ** 2 <= radius**2:
            return idx
    return None


class GraphicalPasswordApp:
    def __init__(self, service: PasswordService | None = None) -> None:
        self.service = service or PasswordService(
            storage_path=Path.home() / ".graphical_password_lab8.json"
        )
        self.state = PatternInputState()
        self.centers = _dot_centers()

        self.root = tk.Tk()
        self.mode = tk.StringVar(self.root, value="unlock")
        self.root.title("Графический пароль — вариант 8")
        self.root.resizable(False, False)

        w = MARGIN * 2 + CELL * (GRID - 1)
        h = w + 100
        self.canvas = tk.Canvas(self.root, width=w, height=w, bg="#1e1e2e", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        frm = tk.Frame(self.root)
        frm.pack(fill=tk.X, padx=12, pady=(0, 12))
        tk.Radiobutton(frm, text="Разблокировка", variable=self.mode, value="unlock").pack(side=tk.LEFT)
        tk.Radiobutton(frm, text="Задать пароль", variable=self.mode, value="set").pack(side=tk.LEFT, padx=8)
        tk.Button(frm, text="Сброс ввода", command=self._reset).pack(side=tk.RIGHT)

        self.status = tk.Label(self.root, text=self._status_text(), anchor="w")
        self.status.pack(fill=tk.X, padx=12, pady=(0, 8))

        self._draw_grid()
        self.canvas.bind("<Button-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)

    def _status_text(self) -> str:
        if not self.service.is_configured():
            return "Пароль не задан. Выберите «Задать пароль» и нарисуйте шаблон (≥4 точек)."
        return "Пароль задан. Режим разблокировки."

    def _draw_grid(self) -> None:
        self.canvas.delete("all")
        pts = self.state.raw_points
        if len(pts) > 1:
            for a, b in zip(pts, pts[1:]):
                x1, y1 = self.centers[a]
                x2, y2 = self.centers[b]
                self.canvas.create_line(x1, y1, x2, y2, fill="#89b4fa", width=4)
        for idx, (x, y) in enumerate(self.centers):
            fill = "#cba6f7" if idx in pts else "#45475a"
            self.canvas.create_oval(x - DOT_R, y - DOT_R, x + DOT_R, y + DOT_R, fill=fill, outline="#cdd6f4")

    def _reset(self) -> None:
        self.state.reset()
        self._draw_grid()

    def _on_press(self, event: tk.Event) -> None:
        self.state.reset()
        idx = _hit_test(event.x, event.y, self.centers)
        if idx is not None:
            self.state.add_point(idx)
            self._draw_grid()

    def _on_drag(self, event: tk.Event) -> None:
        idx = _hit_test(event.x, event.y, self.centers)
        if idx is not None:
            self.state.add_point(idx)
            self._draw_grid()

    def _on_release(self, _event: tk.Event) -> None:
        ok, _norm, msg = self.state.commit()
        if self.mode.get() == "set":
            if not ok:
                messagebox.showwarning("Неверный шаблон", msg)
                self._reset()
                return
            res = self.service.set_password(self.state.raw_points)
            if res.ok:
                messagebox.showinfo("Готово", "Графический пароль сохранён.")
                self.status.config(text=self._status_text())
            else:
                messagebox.showerror("Ошибка", res.message)
        else:
            if not ok:
                messagebox.showwarning("Неверный ввод", msg)
            else:
                success, text = self.service.verify(self.state.raw_points)
                if success:
                    messagebox.showinfo("Успех", text)
                else:
                    messagebox.showerror("Отказ", text)
        self._reset()

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    GraphicalPasswordApp().run()


if __name__ == "__main__":
    main()