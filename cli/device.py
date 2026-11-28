import typer

import device

device_app = typer.Typer(
    name="device",
    help="Device lock, unlock, app launch, and user switching.",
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
