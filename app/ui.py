from pathlib import Path
from collections import deque

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.layout import Layout
from rich.live import Live
from rich.text import Text

console = Console()


def load_logo():
    try:
        logo_path = Path(__file__).parent / "assets" / "logo.txt"
        with open(logo_path, "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "LogSentinel"


def build_dashboard(failed_attempts, alerts):
    layout = Layout()

    # ===== HEADER =====
    header = Panel(
        "[bold cyan]LogSentinel Live Monitor[/bold cyan]",
        border_style="cyan"
    )

    # ===== STATS =====
    stats = Table(title="Attack Statistics")
    stats.add_column("Metric")
    stats.add_column("Value")

    total_attempts = sum(failed_attempts.values())
    unique_ips = len(failed_attempts)

    high_risk = len([
        ip for ip, count in failed_attempts.items()
        if count >= 5
    ])

    stats.add_row("Failed Attempts", str(total_attempts))
    stats.add_row("Unique IPs", str(unique_ips))
    stats.add_row("High Risk IPs", str(high_risk))

    stats_panel = Panel(stats, border_style="green")

    # ===== ALERTS (LIVE SCROLLING) =====
    alert_text = Text()

    for alert in list(alerts)[-12:]:
        alert_text.append(alert + "\n", style="bold red")

    alerts_panel = Panel(
        alert_text if alerts else Text("No suspicious activity"),
        border_style="red",
        title="Live Alerts"
    )

    # ===== LAYOUT =====
    layout.split_column(
        Layout(header, size=5),
        Layout(stats_panel, size=10),
        Layout(alerts_panel)
    )

    return layout


def live_dashboard(monitor_function):
    failed_attempts = {}
    alerts = deque(maxlen=50)  # 🔥 rolling buffer for smooth live scroll

    def callback(data, recent_alerts):
        nonlocal failed_attempts, alerts

        failed_attempts = data

        for alert in recent_alerts:
            alerts.append(alert)

    console.print(
        Panel(
            load_logo(),
            border_style="cyan",
            title="LogSentinel"
        )
    )

    with Live(
        build_dashboard(failed_attempts, alerts),
        refresh_per_second=2,
        console=console,
        screen=True
    ) as live:

        def updater(data, recent_alerts):
            callback(data, recent_alerts)

            live.update(
                build_dashboard(failed_attempts, alerts)
            )

        monitor_function(updater)


def display_alerts(alerts):
    table = Table(title="Intrusion Alerts")
    table.add_column("Alerts")

    if not alerts:
        table.add_row("No suspicious activity detected")
    else:
        for alert in alerts:
            table.add_row(alert)

    console.print(table)