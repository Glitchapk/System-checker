import time
import platform
import getpass
import tkinter as tk
from tkinter import ttk

import psutil


def format_uptime(seconds: float) -> str:
    seconds = int(seconds)
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    parts.append(f"{hours:02d}h:{minutes:02d}m:{seconds:02d}s")
    return " ".join(parts)


def format_speed(bytes_per_sec: float) -> str:
    """Format a bytes-per-second value into a human-friendly string."""
    if bytes_per_sec < 1024:
        return f"{bytes_per_sec:.0f} B/s"
    kb = bytes_per_sec / 1024
    if kb < 1024:
        return f"{kb:.1f} KB/s"
    mb = kb / 1024
    return f"{mb:.2f} MB/s"


def create_window() -> tuple[tk.Tk, dict[str, tk.Label]]:
    """Create and return the main Tkinter window and a dict of value labels."""
    root = tk.Tk()
    root.title("SysPeek")
    root.resizable(False, False)

    mainframe = ttk.Frame(root, padding="10 10 10 10")
    mainframe.grid(row=0, column=0, sticky="NSEW")

    title_label = ttk.Label(mainframe, text="SysPeek - System Monitor", font=("Segoe UI", 14, "bold"))
    title_label.grid(row=0, column=0, columnspan=2, pady=(0, 5), sticky="W")

    ttk.Separator(mainframe, orient="horizontal").grid(row=1, column=0, columnspan=2, sticky="EW", pady=(0, 5))

    labels: dict[str, tk.Label] = {}

    def add_row(row: int, text: str, key: str) -> None:
        ttk.Label(mainframe, text=text, width=14).grid(row=row, column=0, sticky="W", padx=(0, 5), pady=1)
        value_label = ttk.Label(mainframe, text="", width=30)
        value_label.grid(row=row, column=1, sticky="W", pady=1)
        labels[key] = value_label

    row_idx = 2
    add_row(row_idx, "CPU:", "CPU"); row_idx += 1
    add_row(row_idx, "RAM:", "RAM"); row_idx += 1
    add_row(row_idx, "Disk:", "DISK"); row_idx += 1
    add_row(row_idx, "Net Up:", "NET_UP"); row_idx += 1
    add_row(row_idx, "Net Down:", "NET_DOWN"); row_idx += 1
    add_row(row_idx, "Uptime:", "UPTIME"); row_idx += 1
    add_row(row_idx, "OS:", "OS"); row_idx += 1
    add_row(row_idx, "User:", "USER"); row_idx += 1

    ttk.Separator(mainframe, orient="horizontal").grid(row=row_idx, column=0, columnspan=2, sticky="EW", pady=(5, 5))
    row_idx += 1

    exit_button = ttk.Button(mainframe, text="Exit", command=root.destroy, width=10)
    exit_button.grid(row=row_idx, column=0, columnspan=2, pady=(0, 5))

    return root, labels


def main() -> None:
    os_name = platform.platform()
    username = getpass.getuser()

    # Initial network counters
    net = psutil.net_io_counters()
    state = {
        "prev_bytes_sent": net.bytes_sent,
        "prev_bytes_recv": net.bytes_recv,
        "prev_time": time.time(),
    }

    root, labels = create_window()

    # Static fields
    labels["OS"].config(text=os_name)
    labels["USER"].config(text=username)

    def update_metrics() -> None:
        # Time delta for network speed
        now = time.time()
        dt = now - state["prev_time"]
        if dt <= 0:
            dt = 1e-6

        # CPU, RAM, Disk
        cpu_percent = psutil.cpu_percent(interval=None)
        ram_percent = psutil.virtual_memory().percent
        disk_percent = psutil.disk_usage("/").percent

        # Network speed
        net_inner = psutil.net_io_counters()
        bytes_sent = net_inner.bytes_sent
        bytes_recv = net_inner.bytes_recv
        up_speed = (bytes_sent - state["prev_bytes_sent"]) / dt
        down_speed = (bytes_recv - state["prev_bytes_recv"]) / dt

        state["prev_bytes_sent"] = bytes_sent
        state["prev_bytes_recv"] = bytes_recv
        state["prev_time"] = now

        # Uptime
        boot_time = psutil.boot_time()
        uptime_seconds = time.time() - boot_time

        # Update GUI labels
        labels["CPU"].config(text=f"{cpu_percent:.1f}%")
        labels["RAM"].config(text=f"{ram_percent:.1f}%")
        labels["DISK"].config(text=f"{disk_percent:.1f}%")
        labels["NET_UP"].config(text=format_speed(up_speed))
        labels["NET_DOWN"].config(text=format_speed(down_speed))
        labels["UPTIME"].config(text=format_uptime(uptime_seconds))

        # Schedule next update in 1000 ms
        root.after(1000, update_metrics)

    # Kick off periodic updates and start event loop
    update_metrics()
    root.mainloop()


if __name__ == "__main__":
    main()
