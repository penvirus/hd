import typer

import user


def user_cmd(
    user_id: int | None = typer.Argument(
        None, help="Target Android user ID to switch to.  Omit to list users."
    ),
) -> None:
    """Switch to specific user.  If no user is specified, list all users."""
    if user_id is None:
        for u in user.list_all():
            prefix = "*" if u.current else " "
            line = f"{prefix} {u.user_id:<3} {u.name} ({'running' if u.running else 'stopped'})"

            if u.current:
                typer.secho(line, fg=typer.colors.GREEN, bold=True)
            else:
                typer.echo(line)
    else:
        typer.echo(f"Switched to user {user_id}.")
