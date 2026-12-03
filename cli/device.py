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
