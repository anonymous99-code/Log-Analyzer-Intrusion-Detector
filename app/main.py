import typer

from app.analyzer import analyze_log
from app.intrusion import monitor_logs
from app.ui import display_alerts, live_dashboard

app = typer.Typer()

@app.command()
def scan(logfile: str):

    alerts = analyze_log(logfile)
    display_alerts(alerts)


@app.command()
def live(logfile: str):

    live_dashboard(
        lambda callback:
        monitor_logs(logfile, callback)
    )


def main():
    app()


if __name__ == "__main__":
    main()