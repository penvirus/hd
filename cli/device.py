from pathlib import Path
import typer

import device

device_app = typer.Typer(
    name="device",
    help="Device lock, unlock, app launch, terminate, and screenshot",
    no_args_is_help=True,
)


@device_app.command()
def lock() -> None:
    """Lock the device."""
    device.lock()


@device_app.command()
def unlock() -> None:
    """Wake and unlock the device."""
    device.unlock()


@device_app.command()
def launch() -> None:
    """Launch app."""
    device.launch()


@device_app.command()
def terminate() -> None:
    """Terminate app."""
    device.terminate()


@device_app.command()
def screenshot(
    path: Path = typer.Argument(
        Path("/tmp/hd.png"), help="Path to save the screenshot."
    ),
) -> None:
    """Take a screenshot and save to the given path."""
    device.screenshot(path)
    typer.echo(f"Save to {path}")


@device_app.command()
def wait(
    timeout: float = typer.Option(
        25.0, help="Seconds to wait for the HUD anchor."
    ),
) -> None:
    """Wait until HUD anchor is loaded and ready."""
    try:
        x, y, score = device.wait_until_ready(timeout=timeout)
    except TimeoutError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(f"Ready (anchor at ({x}, {y}), score={score:.2f}).")
