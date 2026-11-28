import typer

from cli.device import device_app
from cli.user import user_cmd

app = typer.Typer(
    name="hd",
    help="Android automation CLI.",
    no_args_is_help=True,
)

app.add_typer(device_app, name="device")
app.command("user")(user_cmd)
