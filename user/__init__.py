import re
import dataclasses

import device

USER_RE = re.compile(r"UserInfo\{(\d+):([^:}]+):[^}]+\}(?:\s+(running))?")


@dataclasses.dataclass(frozen=True)
class AndroidUser:
    user_id: int
    name: str
    running: bool
    current: bool


def get_current_user() -> int:
    out = device.get_device().shell("am get-current-user").output.strip()
    return int(out)


def list_all() -> list[AndroidUser]:
    users: list[AndroidUser] = []
    current_user = get_current_user()

    out = device.get_device().shell("pm list users").output
    for line in out.splitlines():
        match = USER_RE.search(line)
        if match is None:
            continue

        users.append(
            AndroidUser(
                user_id=int(match.group(1)),
                name=match.group(2),
                running=match.group(3) == "running",
                current=int(match.group(1))==current_user,
            )
        )

    return users


def switch_to(user_id: int) -> None:
    users = list_all()
    target = next((u for u in users if u.user_id == user_id), None)
    if target is None:
        raise ValueError(f"Unknown user {user_id}")

    if target.current:
        return

    res = device.get_device().shell(f"am switch-user {user_id}")
    if res.exit_code != 0:
        raise RuntimeError(f"Failed to switch to user {user_id}: {res.output.strip()}")
